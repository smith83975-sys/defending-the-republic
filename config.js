// Site configuration. Edit these values, no build step needed.
window.SITE_CONFIG = {
  SITE_NAME: "Defending the Republic",
  TAGLINE: "Tracking Communist Goals in American Media",
  // Public URL once published (used in share links / Open Graph). Leave "" to use the current page URL.
  SITE_URL: "https://smith83975-sys.github.io/defending-the-republic/",
  // Stripe Payment Link (or other hosted donation page). Leave "" and every donate button shows "Donations opening soon".
  DONATE_URL: "https://donate.stripe.com/5kQeVfgnz5NV8Wt8D3dfG03",
  // Optional PayPal donation link. Leave "" to hide.
  PAYPAL_URL: "",
  // Suggested tiers (USD). The hosted payment page lets donors choose / enter the amount.
  DONATE_TIERS: [10, 25, 50, 100],
  // Newsletter: POST endpoint of a hosted form service (e.g. Formspree, Buttondown, Mailchimp embed action). "" = disabled.
  NEWSLETTER_ENDPOINT: "",
  // Browser re-fetches the JSON this often (ms), no page reload.
  REFRESH_MS: 60 * 1000,
  // The workflow runs every CHECK_EVERY_MIN minutes. If the data is older than STALE_MIN, the page says "Update delayed" instead of LIVE.
  CHECK_EVERY_MIN: 15,
  STALE_MIN: 45
};
