# Web kit (Lit)

Components for Compass's desktop pages (chrome://compass-* WebUI), on
Chromium's Lit (`CrLitElement`). They read the tokens from
`generated/css/compass_tokens.css`.

First to move here, from Compass's `resources/sidebar/`:

- The settings window's rows and groups (`settings_window/layout.ts`,
  `window.css`): row, row group, caption, switch row, select row.
- `compass-icon` (`compass_icon.ts`) and the settings icon tile
  (`settings_window/icon.ts`).
- Pickers: `emoji_picker`, `glyph_picker`.
- Buttons: pill and icon buttons as `window.css` styles them.
- Notices: `update_notice`, `whats_new_notice` share a shape.
