# Android kit (Jetpack Compose)

Compose components for Compass for Android, on Material 3. They read
`CompassTokens` (`generated/kotlin/`).

First to move here, from Compass's `android/java/src/it/cipi1965/compass/`:

- From `shell/CompassStyle.kt`: `CardSection`, `CardRow`, `CompassSheet`,
  `SiteIcon`, `SiteTile`, `Sym`, `MenuIcon`, `floatingGlass`, and the
  theme (`CompassTheme`, `compassColors`).
- `SwitchRow`, written four times (`ClaudeChatUi.kt`, `SyncScreenUi.kt`,
  `CompassSettingsUi.kt`, `autofill/PasswordsActivity.kt`): one component.
- `Header`, written five times with different content: a shared header
  scaffold (title, back, actions).
