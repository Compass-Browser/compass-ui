# Web kit (WebUI)

Styles and components for Compass's desktop pages (chrome://compass-*
WebUI), built in a Chromium checkout as a WebUI library (`BUILD.gn`,
`build_webui` with `generate_grdp`). A page bundle adds the grdp and
serves the kit under `/compass_ui/`; TypeScript reaches its modules through
a path mapping, as Chromium's own pages share `signin`'s styles:

```gn
ts_deps = [ "//compass/third_party/compass_ui/web:build_ts" ]
ts_path_mappings = [ "/compass_ui/pill.css.js|" + rebase_path(
    "$root_gen_dir/compass/third_party/compass_ui/web/tsc/pill.css.d.ts",
    target_gen_dir) ]
extra_grdp_deps = [ "//compass/third_party/compass_ui/web:build_grdp" ]
extra_grdp_files =
    [ "$root_gen_dir/compass/third_party/compass_ui/web/resources.grdp" ]
```

| File | Served as | What |
|---|---|---|
| `bubble.css` | `/compass_ui/bubble.css` | A bubble page's document: the default colors (`--background`, `--card`, `--pill`, `--track`, `--hairline`, `--text`, `--text-dim`, `--accent`, `--danger`) and the page's base. Link it after `/compass_tokens.css` |
| `pill.css` | `/compass_ui/pill.css.js` | Raised pill buttons for a Lit element: `.pill`, `.primary`, `.danger`, `.danger-fill`. Put `getCss()` before the element's own styles |

```ts
import {getCss as getPillCss} from '/compass_ui/pill.css.js';
// ...
static override get styles() {
  return [getPillCss(), getCss()];
}
```

They read `--radius-*` from the tokens (`generated/css/compass_tokens.css`).

## Next

- The settings window's rows and groups (`settings_window/layout.ts`,
  `window.css`): row, row group, caption, switch row, select row. Its pill
  (`button.pill`, on the window's `--raised` colors) is a second variant
  of `pill.css` to fold in.
- The big rounded pill of What's New and Welcome (`.pill`, `.pill.primary`
  on `--chip`), written twice.
- `compass-icon` (`compass_icon.ts`, which needs the generated Solar
  icons) and the settings icon tile (`settings_window/icon.ts`).
- Pickers: `emoji_picker`, `glyph_picker`.
- The switch (`.switch`), written in the settings window, the space
  editor, What's New and Welcome.
