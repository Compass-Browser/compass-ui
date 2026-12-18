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
| `window_colors.css` | `/compass_ui/window_colors.css` | A window's colors, as the system's settings windows have them, light and dark, tinted with the page's `--space`: `--fg`, `--fg-dim`, `--fg-faint`, `--line`, `--line-strong`, `--tint`, `--press`, `--accent` (and `-soft`, `-ring`, `-text`), `--danger`, `--window-background` (with `--translucency`), `--group`, `--selected`, `--hover`, `--field`, `--raised` and their shadows. Link it after `/compass_tokens.css`; a page with a base of its own can link it alone |
| `window.css` | `/compass_ui/window.css` | A window's page base on those colors: its text, background, `[hidden]` and focus rings |
| `list.css` | `/compass_ui/list.css` | Grouped lists: `.row-group` (`.group-title`, `.group`, `.group-note`, `.group-header`, `.group-footer`), `.row` (a `.tile`, `.row-icon` or app icon, `.row-text` with `.row-label` and `.row-detail`, then a control or `.row-trail`; `.control-row`, `.confirm-row`, `.flash`), tiles in eleven colors (`data-color`, `.letter`, `.large`) or an illustration (`data-pic`), a page's header (`.page-header`, `.page-title`, `.page-blurb`, `.subpage-title`), the way back (`.back`), a list of pages (`.page-item`), `.actions`, `.status` dots, `.secret` text. Icons in them follow `--icon-size` and `--icon-stroke` |
| `controls.css` | `/compass_ui/controls.css` | A window's controls, sized for its rows: `select.popup` (its chevrons the page's `--chevrons` image), `button.pill` (`.accent`, `.small`, `.danger`, `.move`), `input.field` (`.filter`, `.number`), `textarea.field`, `input.check`, `.inline-switch` |
| `emoji_picker.ts` | `/compass_ui/emoji_picker.js` | `<compass-emoji-picker>`: a search field, the emoji groups as tabs, and a grid; `.selected` (the emoji shown as picked), `.labels` (its words in the page's language: `EmojiPickerLabels`, English by default); fires `emoji-pick` with `{emoji}`. Its emoji (`emoji_data.ts`, loaded when a picker first opens) are Unicode's, with CLDR's English names and keywords, which search matches: `emoji/README.md`. Its height is `--emoji-picker-height` |
| `layout.ts` | `/compass_ui/layout.js` | `renderLayout(layout, rows)`: a page's groups (caption, rows, note) from an element's row templates, leaving out the rows it doesn't have; `embeddedViews()`; `applyPics(root, layout, base)`, the rows' illustrations (`<base><name>.svg`, `_dark.svg`) |

```ts
import {getCss as getPillCss} from '/compass_ui/pill.css.js';
// ...
static override get styles() {
  return [getPillCss(), getCss()];
}
```

They read `--radius-*` from the tokens (`generated/css/compass_tokens.css`).

A window's page links `window_colors.css`, `window.css`, `list.css` and
`controls.css`, in that order, then its own sheet; Compass's settings
window and chrome://compass-import do, and Compass's look for upstream's
chrome://downloads and chrome://extensions links `window_colors.css`.

## Staying in Compass

A component moves here if it could be used anywhere else, even if Compass
uses it once. What stays is bound to Compass's own state or data:

- The settings window's frame: its toolbar of sections and search, the
  page list's column, the panes' own parts (spaces, About), and the
  re-skinning of Compass's settings sections inside it.
- `compass-icon` and the icon tiles: they draw Compass's generated Solar
  icon set (`ui/solar_icons`), which would have to move with them.
- The glyph picker: it draws Compass's space glyphs with `compass-icon`.
