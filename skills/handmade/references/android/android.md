# Android

Follow Material 3 through its tokens and components, in Jetpack Compose where the project uses it. A ported iPhone screen is the most common mistake. IDs refer to `review-checklist.md`.

## Structure

- **AN1 Back:** system Back always works, goes where the user expects, and supports the predictive back preview. No extra back button at the bottom, no "press again to exit".
- **AN2 Navigation:** three to five top places. A navigation bar on phones, a rail from 600 dp wide, an expanded rail or drawer from about 1200 dp. Let the adaptive navigation component choose.
- **AN3 Edge to edge:** draw behind the system bars and use window insets for content, the keyboard and the gesture area. It is the default for apps that target Android 15 or later.
- **Large screens and foldables:** two panes for list and detail from 840 dp. Never lock the orientation. Keep state through folding, resizing and rotation.

## Touch and text

- **AN4 Targets** are 48 dp or more, with 8 dp between them.
- **AN5 Text** in `sp`, tested at 200% font size and the largest display size. Rows grow, nothing is cut.
- Ripples on what can be pressed. Long press only for things that can also be done another way.
- Name icon buttons with `contentDescription`. Pass `null` for decoration. Test with TalkBack.

## Look

- Colours come from `MaterialTheme.colorScheme` roles, never fixed hex values. Support dark theme, and dynamic colour where the brand allows it.
- Use the type scale and shape scale. Elevation is mostly tone, not shadow.
- One floating action button at most, for the screen's main act.
- The newer expressive components suit moments that deserve energy. Dense work screens stay calm.
- System fonts and Material Symbols unless the brand says otherwise. No iOS chevrons, switches or segmented controls.

## Motion

Use the platform's motion scheme. Things leaving the screen for good may accelerate out here. That is the platform's own convention and the one exception to `core/motion.md`. Respect "Remove animations" in the system settings.

## Behaviour

- **AN6 Permissions** when the feature is used, one at a time, with a reason. After a second refusal, explain and link to settings. Prefer the photo picker, which needs no permission.
- Notifications have channels with real names, ask at a sensible moment, and open the right screen.
- Snackbars for undo and short results. Above the navigation bar and the button, not over them.
- Predictable process death: come back to the same place with the same text in the fields.
- Share, copy and open links through the system sheets.
- Offline and slow networks are normal. Show saved content with its age.

## Check

Smallest phone and a tablet, light and dark, font at 200%, gesture and three-button navigation, TalkBack through the main task, one rotation in the middle of a form, and "Don't keep activities" switched on in developer options.
