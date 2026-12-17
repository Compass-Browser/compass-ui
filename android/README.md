# Android kit (Jetpack Compose)

Compose components for Compass for Android, on Material 3, in the package
`it.cipi1965.compass.ui` (`src/main/kotlin/`). They read `CompassTokens`
(`generated/kotlin/`). The kit has no resources: an app passes its own
icons and strings.

| Component | What | Replaces in Compass |
|---|---|---|
| `SwitchRow` | A setting that's on or off: title, optional subtitle, a switch; the whole row toggles it (one target for TalkBack, role Switch) | Four private copies: settings, passwords, sync, AI chat |
| `CardGroup`, `CardSection` | A rounded group of rows on a tonal fill, and the same under a section title | Compass's `Card` and `CardSection` (settings, menus, sheets, the command bar) |
| `CardRow` | A card's row: leading icon, headline, optional supporting text, optional trailing item | Compass's `CardRow` (its unused `first` argument is gone; `trailing` is a slot) |
| `ListIcon` | A list item's leading icon: a 24 dp glyph in onSurfaceVariant, in a 40 dp box | The body of Compass's `MenuIcon`, which now passes its drawable |
| `ModalSheet` | A Material bottom sheet, open or hidden, that also slides away when `open` turns false; the window insets are the caller's | Compass's `CompassSheet`, now a wrapper that passes Material's modal insets (or none, edge to edge) |
| `PageHeader` | A full-screen page's bar: back (with a spoken label), title (a heading), actions | The same 64 dp bar written out on six screens (whose back buttons had no label) |

```kotlin
SwitchRow(
    title = "Block Ads",
    subtitle = "On every site",
    checked = on,
    onCheckedChange = { on = it },
)

PageHeader(
    title = "History",
    onBack = { finish() },
    backIcon = painterResource(R.drawable.arrow_back),
    backLabel = stringResource(R.string.back),
) {
    TextButton(onClick = clear) { Text("Clear") }
}
```

## Building

Compass compiles these sources in its own GN build, against Chromium's
AndroidX. For CI, `build.gradle.kts` makes them an Android library against
current stable Compose:

```sh
gradle -p android assembleRelease   # JDK 17 or 21, ANDROID_HOME set
```

## Staying in Compass

- The theme (`CompassTheme`, `compassColors`, the space tint) and
  `SiteIcon` / `SiteTile` (Chrome's favicons): they read Compass's
  browser state.
- The AI chat's settings pages' title row (`PageTitle`): a candidate for
  `PageHeader` once those pages are full-screen.

## Material 3 versions

Compass builds the kit against the Material 3 snapshot Chromium ships,
with warnings as errors; CI builds it against stable Compose. Where the
two disagree (`ModalSheet`: the snapshot deprecates
`rememberModalBottomSheetState` and `BottomSheetDefaults.windowInsets`,
which are all stable has), the kit uses what stable has and suppresses
the deprecation, with a note on when to move.
