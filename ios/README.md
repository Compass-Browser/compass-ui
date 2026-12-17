# iOS kit (SwiftUI)

SwiftUI components for Compass for iOS: the `CompassUI` library of
`Package.swift`, next to `CompassTokens`, in `Sources/CompassUI/`. The
names match the Android kit's. The kit has no resources: an app passes its
own icons and strings.

| Component | What |
|---|---|
| `CardGroup` | A light rounded card, its rows split by hairlines (the first one hidden) |
| `CardSection` | A small uppercase title over a `CardGroup` |
| `CardRow` | A row: a leading icon tile, a title over a dimmed subtitle, an optional trailing hint, the whole row a button |
| `RowPressStyle` | Rows dim slightly while pressed, without the system tint |
| `CardDefaults` | The card's shape, row height and fill |

```swift
CardSection("History") {
  CardRow(title: page.title, subtitle: page.host, action: { open(page) }) {
    SiteTile(url: page.url)
  } trailing: {
    Image(systemName: "arrow.right")
  }
}
```

Compass adds a `CardRow` initializer that takes one of its icons' names
as the trailing hint (`ios/App/Views/Theme.swift`).

## Building

The kit is SwiftUI on iOS (`#if canImport(SwiftUI) && canImport(UIKit)`):
elsewhere the module is empty, so CI's Linux `swift build` only checks
that the package resolves. Check the code itself against the iOS SDK:

```sh
xcrun -sdk iphonesimulator swiftc -swift-version 6 \
  -target arm64-apple-ios17.0-simulator -typecheck ios/Sources/CompassUI/*.swift
```

## Next

- The page menu's tiles (`Tile`, `TileLabel`, `WideButton`) and the
  settings rows (`SettingsLabel`, `tileLabel()`), once they take icons
  from the app rather than its asset catalog.
- The AI chat's change lines with Undo (memory's and Boosts', the same
  layout written twice).
- Staying in the app, since they read its state or assets: `Theme.swift`'s
  space tint and `SiteIcon`, `Icons.swift`'s `Icon`.
