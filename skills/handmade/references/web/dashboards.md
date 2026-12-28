# Dashboards, tables and other work screens

People use these for hours and don't look at the design. The aim is to find what needs them, act, and trust the number.

## Start from the question

Write the two or three questions the person opens this screen to answer. The most urgent one gets the top left and the most space. A row of four equal number cards answers none of them, so earn each card: what would someone do differently if it changed?

- A number needs its comparison (since when, against what), its unit, its time range and when it was last updated.
- Colour marks what is wrong or needs action. If everything is coloured, nothing is.
- Put the exceptions first and the totals later.

## Look at the neighbours

Before a new screen, open two existing ones. Match the page title, the place of actions, filters, table density and empty states. Consistency is worth more here than a better idea.

## Tables

- Text left, numbers right with tabular figures, headers aligned with their column.
- First column identifies the row and stays put when scrolling sideways. Header stays put when scrolling down.
- Row height 32 to 44 px. Offer a compact setting if people live here.
- Lines between rows or stripes, not both, and rarely lines between columns.
- Sorting shows its column and direction, and holds while data refreshes. Rows never move under the pointer.
- Row actions: one or two visible on focus and hover, the rest in a menu that is always reachable by keyboard and touch.
- Selection shows the count and what can be done with it. "Select all" says whether it means this page or everything.
- Ten thousand rows: page or virtualise, and keep find-in-page or a search that works.
- On a phone, keep the two columns that matter and open the rest, or scroll inside the table with a visible edge.

## Filters and search

- Active filters are visible, named and removable one by one, with "Clear all".
- Filters live in the URL, so a view can be shared and Back works.
- No results says which filters caused it and offers to clear them.
- Save views people rebuild every day.

## Editing in place

- Click, type, Enter saves, Esc restores. The old value is one undo away.
- Show saving on the cell, failure on the cell, and keep the typed value.
- Two people editing: say who changed it, and don't silently overwrite.

## Frame

- Sidebar 220 to 260 px, collapsible, same order everywhere, current place marked by more than colour.
- Detail in a side panel when people compare rows. A full page when they work on one thing for a while. A dialog only for a short, blocking decision.
- One primary action per screen.
- Keyboard: `/` or ⌘K for search, arrows in lists, shortcuts shown in menus.

## Permissions, freshness and trust

- Say what a person can't do and who can, rather than hiding it, unless its existence is private.
- Stale data says how old it is. Failed data never shows as zero.
- Dangerous bulk actions name the count and allow undo (`core/interaction-feedback.md` §4).
