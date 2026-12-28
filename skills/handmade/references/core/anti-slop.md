# Anti-Slop Rules

"AI slop" = output that is technically fine but generic, padded, decorative, and obviously made without a point of view. Users notice it at once and trust the product less. Apply to every surface.

This file is the first wave: what models do by default. `ai-tells.md` is the second: what they do once they've been told to avoid this. Read both before building anything visual.

## The test
Before shipping any screen, page, or output, ask:
1. **Could this be any product?** If you swap the logo and nothing feels wrong, it's slop.
2. **Does every element earn its place?** Delete anything decorative that doesn't aid understanding or brand.
3. **Was it chosen?** Someone can say why this colour, this face, this layout, with a reason that belongs to this product. "It looks clean" isn't one.
4. **Is every word doing work?** Read copy aloud; cut 30%.

## Visual slop — never by default
- Purple→blue / pink→orange gradients on white; gradient text on headlines; glowing blurred "blob" backgrounds.
- Glassmorphism everywhere (frosted cards over random gradient) — on macOS use *system* materials only where Apple does (sidebars, popovers, toolbars), never stacked.
- Every card with the same big radius + drop shadow + 1px border + hover lift.
- Emoji as icons (🚀 ✨ 🔥 ⚡) in UI, headings, feature lists, buttons, or CLI output.
- Icon in a colored rounded square in front of every feature bullet, 3-column grid of identical feature cards.
- Centered everything; giant hero with vague headline + two buttons + fake dashboard screenshot.
- Arbitrary spacing (13px here, 22px there). Use a scale (4/8-pt) and stick to it.
- Random font pairings; 5+ font sizes on one screen; all-caps tracking-wide labels everywhere.
- Fake data that looks fake ("John Doe", "Lorem ipsum", "$1,234.56", "Acme Inc").
- Loading spinners for content that could be skeletons; skeletons that don't match the final layout.
- Over-animation: everything fades/slides up on scroll, parallax, hover-scale on non-interactive things.
- Dark mode that's just inverted, with pure #000 and pure #FFF text.

### Instead
- **Native apps (macOS):** use SF system font, semantic colors, system controls, the app's accent color. Distinctiveness comes from *layout, information design, icon, and interaction quality* — not custom chrome. A native app that looks native is not slop.
- **Websites:** pick a deliberate direction (one display face with character + one text face, or a single well-tuned family), a restrained palette with one accent, real product screenshots/video at real size, a layout grid, and one memorable detail. Commit to it.
- **Terminal:** default foreground plus 2–3 semantic colors (error red, warning yellow, success green, dim for secondary). Bold sparingly. No rainbow.

## Copy slop — banned phrases & patterns
- "Unlock", "unleash", "supercharge", "elevate", "empower", "revolutionize", "seamless(ly)", "effortless(ly)", "cutting-edge", "next-generation", "game-changer", "robust", "powerful", "leverage", "delve", "in today's fast-paced world", "take X to the next level", "Say goodbye to…", "Look no further".
- Triplets for rhythm ("Fast. Simple. Powerful.") with no specifics.
- Headings that are questions answered by the next line. Exclamation marks in UI.
- "Welcome to X!" banners; "Get started" as the only explanation.
- Feature lists of adjectives. Replace with **specific capability + concrete number/example**: "Search 10,000 clipboard items in under 50 ms" beats "Blazing-fast search".
- Fake social proof, invented testimonials, made-up stats, fake logos ("Trusted by 10,000+ teams"). Never fabricate. Use real quotes with permission or omit.

## Code/UX slop in implementation
- Generic `catch { print(error) }` / `console.error` with no UI path.
- Toast for everything (success toasts for actions whose result is already visible).
- Modal dialogs for information that could be inline.
- Settings screens dumping every option; no defaults chosen.
- Over-commented code narrating the obvious; TODO placeholders left in UI ("Coming soon!" buttons).
- Duplicate components with slightly different styles instead of reusing one.
- CLI output with banners, ASCII art logos on every run, "🎉 Done!" — print the result, not a celebration.

## When unsure, subtract
Remove one element, one color, one font size, one sentence. Reassess. Repeat until removing anything would hurt.
