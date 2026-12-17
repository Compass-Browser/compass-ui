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
    target_gen_dir) ]  # and one per module the page imports
extra_grdp_deps = [ "//compass/third_party/compass_ui/web:build_grdp" ]
extra_grdp_files =
    [ "$root_gen_dir/compass/third_party/compass_ui/web/resources.grdp" ]
```

| File | Served as | What |
|---|---|---|
| `bubble.css` | `/compass_ui/bubble.css` | A bubble page's document: the default colors (`--background`, `--card`, `--pill`, `--track`, `--hairline`, `--text`, `--text-dim`, `--accent`, `--danger`) and the page's base. Link it after `/compass_tokens.css` |
| `pill.css` | `/compass_ui/pill.css.js` | Raised pill buttons for a Lit element: `.pill`, `.primary`, `.danger`, `.danger-fill`. Put `getCss()` before the element's own styles |
| `switch.css` | `/compass_ui/switch.css.js` | A switch, on `<input type="checkbox" class="switch">` or `<button class="switch" role="switch" aria-checked>`: a 34 × 20 track, a 16-pixel knob that springs across (right to left too). Colors: `--switch-off`, `--switch-on` (the accent by default). No `:host` rules, so a page can adopt it in its document |
| `site.css` | `/compass_ui/site.css` | A page in compassbrowser.org's look: the Geist and Instrument Serif faces (served by the page under `/fonts/`), the website's palette, light and dark (`--bg`, `--surface`, `--chip`, `--text`, `--muted`, `--accent`, `--accent-text`, `--sans`, `--serif`…), and the page's base |
| `site_pill.css` | `/compass_ui/site_pill.css.js` | The website's rounded buttons, on `site.css`'s palette: `.pill`, `.pill.primary` |
| `adopt.ts` | `/compass_ui/adopt.js` | `adoptInDocument(getCss())`: a style module for a page whose controls are in the document rather than a shadow root; each sheet once |

```ts
import {getCss as getPillCss} from '/compass_ui/pill.css.js';
// ...
static override get styles() {
  return [getPillCss(), getCss()];
}
```

They read `--radius-*` from the tokens (`generated/css/compass_tokens.css`).

## Staying in Compass

- The settings window's rows, groups and layout (`settings_window/layout.ts`,
  `window.css`): one page uses them; they move here when a second does.
- The settings window's pill (`button.pill`, with small, danger, move and
  pressed variants, sized for its rows): its own system on the window's
  `--raised` and `--control-shadow`, not a copy of `pill.css`.
- `compass-icon` and the icon tiles: they draw Compass's generated Solar
  icon set (`ui/solar_icons`), which would have to move with them.
- The emoji and glyph pickers: built on Compass's emoji data and space
  glyphs.
