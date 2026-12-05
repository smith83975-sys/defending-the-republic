#!/usr/bin/env bash
# Box-side replacement for the GitHub Actions schedules (the gh token has no `workflow` scope).
#   box_updater.sh cycle   run one cycle now (15-min job; plus daily/weekly/monthly jobs when due)
#   box_updater.sh loop    run forever, one cycle at each :00/:15/:30/:45
#   box_updater.sh start   start the loop in the background if it is not already running (self-start check)
#   box_updater.sh status  show loop pid, last runs
# Commits ONLY data files, never .github. State and logs live outside the repo: /workspace/party-tracker-runner/
set -u
REPO=/workspace/party-tracker
RUN=/workspace/party-tracker-runner
LOGS=$RUN/logs; STATE=$RUN/state
mkdir -p "$LOGS" "$STATE"
export PATH=/usr/local/bin:/usr/bin:/bin:$HOME/.local/bin:$PATH
PY=${PYTHON:-python3}
log() { echo "[$(date '+%F %T %Z')] $*" | tee -a "$LOGS/updater.log"; }

commit_push() {  # $1 = message; remaining = paths to add (data only)
  local msg=$1; shift
  cd "$REPO" || return 1
  git config user.name "battle-reports-bot"; git config user.email "342546096+smith83975-sys@users.noreply.github.com"
  git add -- "$@" 2>>"$LOGS/updater.log"
  if git diff --cached --quiet; then log "no data changes ($msg)"; return 0; fi
  git commit -q -m "$msg: $(date -u +'%Y-%m-%d %H:%M UTC')" || return 1
  for i in 1 2 3; do
    git pull --rebase --autostash -q origin main >>"$LOGS/updater.log" 2>&1 || { git rebase --abort 2>/dev/null; }
    if git push -q origin main >>"$LOGS/updater.log" 2>&1; then log "pushed: $msg ($(git rev-parse --short HEAD))"; return 0; fi
    sleep 5
  done
  log "PUSH FAILED: $msg"; return 1
}

step() { local t=$1; shift; log "run: $*"; timeout "$t" "$@" >>"$LOGS/steps.log" 2>&1; local rc=$?; [ $rc -ne 0 ] && log "step exit $rc: $*"; return $rc; }

cycle() {
  exec 9>"$RUN/state/cycle.lock"
  if ! flock -n 9; then log "another cycle is running; skipping"; return 0; fi
  cd "$REPO" || exit 1
  git pull --rebase --autostash -q origin main >>"$LOGS/updater.log" 2>&1 || { git rebase --abort 2>/dev/null; log "pull failed (continuing)"; }
  log "=== cycle start ==="
  local now_utc_h=$(date -u +%H) today=$(date -u +%F) week=$(date -u +%G-W%V) month=$(date -u +%Y-%m) dow=$(date -u +%u) dom=$(date -u +%d)
  # --- every 15 min (update.yml) ---
  step 780 $PY scripts/fetch_news.py
  step 600 $PY scripts/blackout.py
  commit_push "Battle reports" data/matches.json data/feed_status.json data/articles.json data/feed_cache.json data/blackout/
  # --- daily 11:00 UTC (daily.yml) ---
  if [ "$now_utc_h" -ge 11 ] && [ "$(cat $STATE/daily 2>/dev/null)" != "$today" ]; then
    step 2000 $PY scripts/blackout.py
    step 1200 $PY scripts/records_watch_search.py
    step 1500 $PY scripts/build_agency_contacts.py
    commit_push "Daily: blackout archive, records candidates, agency contacts" data/ && echo "$today" > $STATE/daily
  fi
  # --- weekly, Monday 09:00 UTC (contacts.yml) ---
  if [ "$dow" = 1 ] && [ "$now_utc_h" -ge 9 ] && [ "$(cat $STATE/weekly 2>/dev/null)" != "$week" ]; then
    step 1700 bash -c "$PY scripts/build_contacts.py && $PY scripts/finalize_contacts.py"
    commit_push "Weekly contacts refresh" data/media_contacts.json data/media_contacts_raw.json && echo "$week" > $STATE/weekly
  fi
  # --- monthly, day 1 12:00 UTC (ownership.yml) ---
  if [ "$dom" = 01 ] && [ "$now_utc_h" -ge 12 ] && [ "$(cat $STATE/monthly 2>/dev/null)" != "$month" ]; then
    step 1100 $PY scripts/build_ownership.py
    commit_push "Monthly ownership recheck" data/ownership.json && echo "$month" > $STATE/monthly
  fi
  date -u +%FT%TZ > $STATE/last_cycle_ok
  log "=== cycle end ==="
}

loop() {
  echo $$ > "$RUN/state/loop.pid"
  log "loop started pid $$"
  while true; do
    local now=$(date +%s); local next=$(( (now/900 + 1) * 900 ))
    sleep $(( next - now ))
    cycle
  done
}

is_running() { local p; p=$(cat "$RUN/state/loop.pid" 2>/dev/null) && [ -n "$p" ] && kill -0 "$p" 2>/dev/null && grep -q box_updater "/proc/$p/cmdline" 2>/dev/null; }

case "${1:-cycle}" in
  cycle) cycle ;;
  loop) loop ;;
  start) if is_running; then echo "loop already running, pid $(cat $RUN/state/loop.pid)"; else
           setsid nohup "$REPO/scripts/box_updater.sh" loop >>"$LOGS/loop.out" 2>&1 < /dev/null & disown; sleep 1; echo "started loop, pid $(cat $RUN/state/loop.pid 2>/dev/null)"; fi ;;
  status) if is_running; then echo "loop running, pid $(cat $RUN/state/loop.pid)"; else echo "loop NOT running"; fi; echo "last ok cycle: $(cat $STATE/last_cycle_ok 2>/dev/null)"; tail -5 "$LOGS/updater.log" ;;
  *) echo "usage: $0 cycle|loop|start|status"; exit 2 ;;
esac
