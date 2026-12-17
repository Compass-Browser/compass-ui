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

## Next

- `CompassSheet` (a `ModalBottomSheet` that also slides away when its
  `open` turns false): it uses `rememberBottomSheetState`, newer than
  the stable Compose CI builds against, so it waits for that to catch up
  or for CI to build against a newer Material 3.
- Staying in Compass for now, since they read its browser state: the theme
  (`CompassTheme`, `compassColors`, the space tint) and `SiteIcon` /
  `SiteTile` (Chrome's favicons).
- The AI chat's settings pages have their own title row (`PageTitle`, an
  `IconButton` and a title in a padded list): a candidate for `PageHeader`
  once those pages are full-screen.
