# Paywalls, pricing, upgrades, licensing

Trust is the product. Dark patterns may win one conversion and lose the user, the review and the word of mouth.

## Pricing page / upgrade screen
- Show the real price, currency, billing period, and what's included. Make annual vs monthly obvious, with the effective monthly price **and** the total charged.
- State the free tier's limits concretely ("100 snippets of history", not "Limited history").
- Include taxes/VAT and refund policy, link to the terms, and say how to cancel in one sentence.
- If there's a trial: its length, whether a card is required, what happens when it ends, and a reminder before charging (email or notification, 2–3 days ahead).
- Highlight a recommended plan if it's genuinely the best fit for most people. Max 3–4 plans.
- Use real comparison rows, not 30 checkmarks. Group them and keep the 5–8 that matter.
- Pricing localized (StoreKit/Play prices, `Intl.NumberFormat`) and fitting the region where possible.

## Paywall placement (apps)
- Hit the paywall at a natural moment of value ("You've saved 100 snippets — keep unlimited history with Pro"), not before the first use.
- Show what they'd unlock, with their own data when possible.
- **The close button is visible immediately**, with no delay or tiny low-contrast ✕.
- Restore Purchases is visible (App Store requirement). Account and subscription management are easy to find.
- Don't block the free experience with nags; limit to contextual prompts and one gentle reminder.

## Licensing (direct sale Mac/Windows apps)
- License entry: paste a key or click an activation link from email (deep link `app://activate?key=…`). Validate instantly; specific errors ("This key is for v2; you have v3") with a path to upgrade.
- Offline grace period. Never lock users out of their data when a license lapses. They can always export.
- Show license status and the email it belongs to in Settings or About.
- Paddle, Lemon Squeezy, Stripe, Gumroad checkout: open in the browser or an embedded sheet, then return to the app with a success state that confirms Pro is active.

## Cancellation & downgrade
- Cancelling is as easy as subscribing (required by law in many places). One retention offer at most, then let them go.
- Downgrade keeps data read-only or exportable. Say exactly what will happen before confirming.

## Dark patterns: P0, always flag
- Hidden or delayed close buttons, confirmshaming ("No thanks, I like wasting time")
- Fake countdowns or "only 3 left", fake discounts from inflated reference prices
- A pre-checked add-on, or auto-renew without disclosure
- A free trial that silently converts without notice
- Making the free tier worse after purchase decisions, or bait-and-switch
- Fake testimonials, user counts or "as seen on" logos
