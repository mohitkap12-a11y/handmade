# Worst-case data

A design that works with "Jane Cooper" and three rows hasn't been tested. Real data is longer, emptier and stranger. Run this before calling any list, table, card, form or chart finished.

## 1. Map the fields

For each value on the screen, write where it comes from and what limits it. No limit in the code means no limit in life. Then pick the worst value that is still legal.

| Field | Worst legal values to try |
|---|---|
| Person's name | One letter. "Wolfeschlegelsteinhausenbergerdorff". Two family names. A name in Arabic, in Chinese, in Devanagari |
| Email, URL, path, hash | 80 characters with nowhere to break |
| Title or label | 0, 1 and 200 characters. Line breaks. Emoji. `<b>not bold</b>` |
| Number | 0. Negative. 1,234,567,890.12. A missing value that must not show as 0 |
| Money | A currency with no decimals, one with three, a long code ("CHF 1'234'567.50") |
| Count | 0, 1, 2, 99, 100, 10,000 (check the plural, the badge, the scroll) |
| Date | Today, 31 December, a leap day, another time zone, year 2099, never |
| Image | Missing, 1:4, 4:1, transparent, 12 MB, slow |
| Status | Every value in the enum, plus one the client doesn't know yet |
| List | Empty, one item, ten thousand items, all items selected |
| Text | German for length, Arabic for direction, Thai for no spaces |

## 2. Put it on screen

Add a switch that exists only in development (a query parameter, a story, a SwiftUI preview) with three sets: **typical**, **empty**, **worst**. Never ship it, and never touch real records. For the web, `scripts/render_check.py --stress` fills visible text with long values and reports what breaks.

## 3. Look for these

- Text on top of other text, or cut in the middle of a letter
- A button pushed out of its card, or off the screen
- One long value that makes a whole column or page scroll sideways
- A row that grows and pushes its neighbours out of line
- Numbers that no longer line up on the decimal
- An ellipsis that hides the only part that differs ("invoice-2026-0…")
- `undefined`, `NaN`, `null`, `Invalid Date`, "1 items"
- A missing value that looks like zero

## 4. Decide how each field gives way

- **Wrap** what people must read: names, titles, messages, errors.
- **Truncate** what they only recognise, and always give the full value on hover, on focus and to screen readers. Cut paths and file names in the middle, so the end stays.
- **Clamp** previews to two or three lines, with a way to open them.
- **Never truncate** money, dates, quantities or an error.
- In CSS, a flex or grid child needs `min-width: 0` before it can shrink. Long tokens need `overflow-wrap: anywhere`.

## 5. Report

Sort by what the user loses: **Broken** (can't read or can't act), **Misleading** (the wrong value or state), **Ugly** (works, looks wrong). For each: the field, the value that broke it, where, and the fix. Test the fix with the same value.
