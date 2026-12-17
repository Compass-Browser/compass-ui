# Compass UI

Compass's design system: one set of design tokens for every platform, and a
component kit per platform built on them.

| Folder | What | Used by |
|---|---|---|
| `tokens/tokens.json` | The tokens: corner radii, the space color palette | Everything below |
| `generated/` | The tokens for each platform, written by `tools/generate.py` | CSS, C++, TypeScript, Kotlin, Swift |
| `web/` | Lit components for Compass's desktop pages | Compass desktop (WebUI) |
| `android/` | Jetpack Compose components | Compass for Android |
| `ios/` | SwiftUI components | Compass for iOS |

| Kit | Components |
|---|---|
| Android | `SwitchRow`, `PageHeader`, `CardGroup`, `CardSection`, `CardRow`, `ListIcon`, `ModalSheet` |
| iOS | `CardGroup`, `CardSection`, `CardRow`, `RowPressStyle`, `ChangeLine` |
| Web | `bubble.css`, `pill.css`, `switch.css`, `site.css`, `site_pill.css`, `window_colors.css`, `window.css`, `list.css`, `controls.css`, `layout.ts`, `emoji_picker.ts`, `adopt.ts` |

Each kit's README lists its components, and what stays in Compass and why.
A component belongs here if it could be used anywhere else, even when
Compass uses it in one place; only what's bound to Compass's own state or
data stays there.

## Tokens

| Group | Tokens | Notes |
|---|---|---|
| `radius` | `xs` 4, `sm` 8, `md` 12, `lg` 20, `full` 999 | Nested, an inner radius is the outer one less the gap |
| `spaceColor` | grey (none), blue, purple, pink, red, orange, yellow, green | The color menu's order; grey means no tint |

To change one, edit `tokens/tokens.json`, then:

```sh
tools/generate.py                        # rewrites generated/
python3 -m unittest discover -s tools/tests
```

Commit `tokens.json` and `generated/` together: consumers read
`generated/` as it is and never run the generator. CI fails if they
disagree, and compiles every output.

| Platform | File | Names |
|---|---|---|
| CSS | `generated/css/compass_tokens.css` | `--radius-md`, `--space-color-blue` |
| C++ | `generated/cpp/compass_ui/tokens.h` (GN: `:tokens`) | `compass_ui::radius::kMd`, `compass_ui::space_color::kBlue` |
| TypeScript | `generated/ts/compass_tokens.ts` | `RADIUS.md`, `SPACE_COLORS` |
| Kotlin | `generated/kotlin/…/CompassTokens.kt` | `CompassTokens.Radius.MD`, `CompassTokens.SpaceColor.BLUE` (ARGB) |
| Swift | `CompassTokens` library of `Package.swift` | `CompassTokens.Radius.md`, `CompassTokens.SpaceColor.blue` |

## In Compass

Compass has this repository as a git submodule at `third_party/compass_ui`,
pinned to a commit. `tools/compass build` checks it out when it's missing.
To take a new version: commit here, then in Compass
`git -C third_party/compass_ui pull` and commit the new pointer.

## Emoji

The emoji picker's emoji (`web/emoji_data.ts`, and Android's
`generated/android/raw/compass_emoji_data.txt`) are generated from
Unicode's and CLDR's files by `tools/update_emoji_data.py`: `emoji/README.md`.

## License

BSD-style, as Compass (`LICENSE`); the emoji data is under the Unicode
License V3 (`emoji/LICENSE`).
