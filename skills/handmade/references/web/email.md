# Email (transactional, onboarding, product updates)

Email clients are a hostile rendering environment, and inboxes are crowded. Be clear, small and trustworthy.

## Content
- **From name** = product or person people recognize ("Priya from Stash" / "Stash"). Use a real reply-to that a human reads, never "no-reply" for anything people may answer.
- **Subject** says what's inside, ≤ ~50 chars: "Your Stash license key", "Reset your password", "Stash 2.3: search by app". No clickbait, no ALL CAPS, no emoji walls.
- **Preheader** text set deliberately, not "View in browser".
- **One email, one job, one primary CTA.** A transactional email puts the key info (code, key, amount, date) at the top, in large selectable text.
- Plain, human copy (core/anti-slop.md applies). Product updates: what changed, why it matters, a screenshot, and a link to the full changelog.
- Footer: who sent it and why ("You're receiving this because you bought Stash Pro"), a one-click unsubscribe for non-transactional mail (List-Unsubscribe header plus a link), and a physical address where the law requires it.

## Code & rendering
- Use MJML or React Email (or a tested table-based layout). Inline CSS, ≤ 600 px wide, single column on mobile.
- System font stack. Body text ≥ 16 px, line-height ≥ 1.5. Buttons as bulletproof HTML/CSS (not images), ≥ 44 px tall.
- Every image has `alt` and explicit width/height. The email must make sense with images off. Don't use one big image as the email.
- Dark mode: test Apple Mail, Gmail and Outlook dark rendering. Avoid pure-white logos on transparent backgrounds (provide a dark variant or a padded background). Use `color-scheme` meta and `prefers-color-scheme` where supported.
- Always send a plain-text alternative part.
- Links: full https URLs with UTM parameters only on marketing mail. No link shorteners (spam signal). Codes and keys are not links.
- Test in Litmus/Email on Acid or at least Apple Mail, Gmail web and app, and Outlook desktop.

## Deliverability & trust
- SPF, DKIM and DMARC configured. Send from your own domain. Warm up new domains.
- Transactional mail through a separate stream or subdomain from marketing.
- Never send what users didn't opt into. Respect unsubscribes immediately.

## Flag in review
- `no-reply@` on mails that invite questions. Image-only emails. Missing plain-text part.
- Generic subjects ("Update", "Important!!"). Multiple competing CTAs.
- Fake urgency, fake scarcity, confirmshaming unsubscribe pages.
