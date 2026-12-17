# Android kit (Jetpack Compose)

Compose components for Compass for Android, on Material 3, in the package
`it.cipi1965.compass.ui` (`src/main/kotlin/`). They read `CompassTokens`
(`generated/kotlin/`). The kit has no resources: an app passes its own
icons and strings.

| Component | What | Replaces in Compass |
|---|---|---|
| `SwitchRow` | A setting that's on or off: title, optional subtitle, a switch; the whole row toggles it (one target for TalkBack, role Switch) | Four private copies: settings, passwords, sync, AI chat |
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

- From Compass's `shell/CompassStyle.kt`: `CardSection`, `CardRow`,
  `CompassSheet`, `SiteIcon`, `SiteTile`, `Sym`, `MenuIcon`,
  `floatingGlass`, and the theme (`CompassTheme`, `compassColors`).
- The AI chat's settings pages have their own title row (`PageTitle`, an
  `IconButton` and a title in a padded list): a candidate for `PageHeader`
  once those pages are full-screen.
