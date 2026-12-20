# iOS & iPadOS

Phones are used one-handed, in motion, in sunlight, interrupted. iPad is closer to a Mac than to a big phone.

## Navigation & structure
- `TabView` for 2–5 top-level destinations (bottom tab bar); `NavigationStack` for drill-down; sheets for focused, dismissible tasks; full-screen covers only for immersive or blocking flows.
- Back swipe from the left edge must always work — never break it with custom gestures or hidden nav bars.
- Large titles on top-level lists; inline titles on detail views.
- Don't use hamburger menus. Don't put primary actions only in hidden places.
- iPad: `NavigationSplitView` (sidebar + content + detail), multitasking (Split View, Stage Manager), resizable scenes, pointer hover effects, keyboard shortcuts (`.keyboardShortcut`; hold ⌘ shows the list), drag & drop between apps, multiple windows where documents warrant.

## Touch & layout
- Hit targets ≥ 44×44 pt. Primary actions in the thumb zone (bottom half) on phones.
- Respect safe areas (notch, Dynamic Island, home indicator); keyboard avoidance for inputs.
- **Dynamic Type**: support all sizes up to AX5; use text styles (`.font(.body)`); let layouts reflow vertically at large sizes (`ViewThatFits`, `AnyLayout`); never truncate essential text.
- Support portrait + landscape where sensible; iPad all orientations.
- Dark Mode and Increase Contrast via semantic colors.

## Feedback
- Async contract (core/interaction-feedback §2) still applies. Pull-to-refresh (`.refreshable`) for lists of remote data.
- Haptics (`.sensoryFeedback`) sparingly: success/failure of meaningful actions, selection changes in pickers. Never on every tap.
- Swipe actions on rows (`.swipeActions`) **plus** a context menu (long press) or visible edit mode — gestures alone are undiscoverable.
- Destructive swipe: full-swipe delete + Undo toast/snackbar, or confirm for irreversible.
- Shake-to-undo exists but don't rely on it; provide visible undo.

## Keyboard & input
- Correct `keyboardType`, `textContentType` (`.oneTimeCode`, `.emailAddress`, `.newPassword`) for AutoFill; `.submitLabel`; move focus to next field on return (`@FocusState`).
- Never block paste. Sign in with Apple / passkeys where accounts exist.

## System integration
- Permissions: ask in context with a pre-explanation screen only when the value isn't obvious; handle "denied" with a path to Settings (`UIApplication.openSettingsURLString`).
- Notifications: request after the user does something that benefits; never on first launch.
- Widgets, Live Activities, App Intents/Shortcuts, Spotlight, Share sheet — add where the job benefits, not as a checklist.
- State restoration (`@SceneStorage`) so returning to the app lands where the user was.
- Background tasks finish quickly; show progress for uploads with resumable transfers.

## Performance feel
- Launch to content < 1 s with cached data; skeletons (`.redacted`) while fetching.
- 60/120 fps scrolling: no heavy work in `body`; images downsampled; `List`/`LazyVStack` for long content.

## iOS slop to flag
- Web-style top nav bars with hamburger; tiny tap targets; custom back buttons that break swipe.
- Fixed font sizes (`.system(size:)`) that ignore Dynamic Type.
- Modal on modal on modal. Alerts for success.
- Onboarding carousels of 5 swipe screens with generic illustrations before showing value (see flows/onboarding.md).
- Permission requests stacked on first launch.
- Emoji in tab bar labels; gradient-filled cards everywhere; custom keyboards for normal text.

## Liquid Glass (iOS 26+)
- Use system components (tab bars, toolbars, sheets) to get it automatically; custom `.glassEffect` sparingly on controls floating over content, never on content itself. Gate with `if #available(iOS 26, *)` if your deployment target is lower; respect Reduce Transparency.
