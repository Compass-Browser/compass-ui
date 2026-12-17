# Unicode's emoji, with CLDR's English names and keywords

The emoji the emoji picker offers (`web/emoji_data.ts`, and
`generated/android/raw/compass_emoji_data.txt` for Android), derived from:

- Unicode's `emoji-test.txt` (Emoji 18.0, 2026-04-30): the emoji, their
  order and groups, https://unicode.org/Public/emoji/latest/emoji-test.txt;
- CLDR's `annotations/en.xml` and `annotationsDerived/en.xml`: names and
  search keywords, https://github.com/unicode-org/cldr (main, 2026-11-25).

Both under the Unicode License V3 (`LICENSE`). The data keeps the
fully-qualified emoji up to Emoji 15.0, without skin tone variants.

To update: `tools/update_emoji_data.py`, then the dates and versions here.
