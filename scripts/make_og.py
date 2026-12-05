"""Render assets/og-card.png (1200x630) from scripts/og_card.html with Playwright."""
import pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    import shutil; exe = shutil.which("google-chrome") or shutil.which("chromium"); b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch(); pg = b.new_page(viewport={"width":1200,"height":630})
    pg.goto((root/"scripts/og_card.html").as_uri()); pg.wait_for_timeout(300)
    pg.screenshot(path=str(root/"assets/og-card.png")); b.close()
print("wrote assets/og-card.png")
