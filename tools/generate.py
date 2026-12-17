#!/usr/bin/env python3
# Copyright 2026 The Compass Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.
"""Writes tokens/tokens.json out for every platform, into generated/.

  tools/generate.py           rewrite generated/
  tools/generate.py --check   fail if generated/ isn't what tokens.json gives

No dependencies beyond Python 3.9. Each output says it's generated; edit
tokens/tokens.json and run this instead of editing them.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / 'tokens' / 'tokens.json'
GENERATED = ROOT / 'generated'

LICENSE_LINES = [
    'Copyright 2026 The Compass Authors',
    'Use of this source code is governed by a BSD-style license that can be',
    'found in the LICENSE file.',
]
NOTICE = 'Generated from tokens/tokens.json by tools/generate.py: do not edit.'


class TokenError(Exception):
  pass


# Reading -------------------------------------------------------------------


def _entries(group: dict, name: str) -> list[tuple[str, dict]]:
  """The tokens of |group| in order, without its $-keys."""
  if not isinstance(group, dict):
    raise TokenError('%s: not an object' % name)
  entries = []
  for key, token in group.items():
    if key.startswith('$'):
      continue
    if not key.isidentifier() or not key.islower():
      raise TokenError('%s.%s: names are lowercase identifiers' % (name, key))
    if not isinstance(token, dict) or 'value' not in token:
      raise TokenError('%s.%s: needs a "value"' % (name, key))
    entries.append((key, token))
  if not entries:
    raise TokenError('%s: no tokens' % name)
  return entries


def load(text: str) -> dict:
  """Parses and checks tokens.json: radius as whole px, spaceColor as
  [r, g, b] bytes or null (no color)."""
  data = json.loads(text)
  radius = _entries(data.get('radius'), 'radius')
  for key, token in radius:
    value = token['value']
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
      raise TokenError('radius.%s: a whole number of px' % key)
  colors = _entries(data.get('spaceColor'), 'spaceColor')
  for key, token in colors:
    value = token['value']
    if value is None:
      continue
    if (not isinstance(value, list) or len(value) != 3 or
        not all(isinstance(c, int) and not isinstance(c, bool) and
                0 <= c <= 255 for c in value)):
      raise TokenError('spaceColor.%s: [r, g, b], each 0-255, or null' % key)
  return {'radius': radius, 'spaceColor': colors}


def _camel(key: str) -> str:
  return ''.join(part.capitalize() for part in key.split('_'))


def _hex(rgb: list[int]) -> str:
  return '%02x%02x%02x' % tuple(rgb)


def _description(token: dict) -> str | None:
  text = token.get('description')
  return text if isinstance(text, str) and text else None


# Writing --------------------------------------------------------------------


def css(tokens: dict) -> str:
  lines = ['/* ' + LICENSE_LINES[0]]
  lines += [' * ' + line for line in LICENSE_LINES[1:]]
  lines += [' *', ' * ' + NOTICE + ' */', '', ':root {']
  for key, token in tokens['radius']:
    lines.append('  --radius-%s: %dpx;' % (key, token['value']))
  for key, token in tokens['spaceColor']:
    if token['value'] is not None:
      lines.append('  --space-color-%s: rgb(%d, %d, %d);' %
                   (key, *token['value']))
  lines.append('}')
  return '\n'.join(lines) + '\n'


def cpp(tokens: dict) -> str:
  guard = 'COMPASS_UI_TOKENS_H_'
  lines = ['// ' + line for line in LICENSE_LINES]
  lines += ['', '// ' + NOTICE, '', '#ifndef ' + guard, '#define ' + guard,
            '', '#include <cstdint>', '', 'namespace compass_ui {', '',
            'namespace radius {']
  for key, token in tokens['radius']:
    if description := _description(token):
      lines.append('// ' + description)
    lines.append('inline constexpr int k%s = %d;' %
                 (_camel(key), token['value']))
  lines += ['}  // namespace radius', '',
            'struct Rgb {', '  uint8_t r;', '  uint8_t g;', '  uint8_t b;',
            '};', '', '// The space colors that are colors (grey is none).',
            'namespace space_color {']
  for key, token in tokens['spaceColor']:
    if token['value'] is not None:
      lines.append('inline constexpr Rgb k%s{%d, %d, %d};' %
                   (_camel(key), *token['value']))
  lines += ['}  // namespace space_color', '', '}  // namespace compass_ui',
            '', '#endif  // ' + guard]
  return '\n'.join(lines) + '\n'


def ts(tokens: dict) -> str:
  lines = ['// ' + line for line in LICENSE_LINES]
  lines += ['', '// ' + NOTICE, '', 'export const RADIUS = {']
  for key, token in tokens['radius']:
    lines.append('  %s: %d,' % (key, token['value']))
  lines += ['} as const;', '',
            '// [red, green, blue], or null for no color (grey), in the color',
            "// menu's order.",
            'export const SPACE_COLORS: ReadonlyArray<{',
            '  key: string,',
            '  rgb: readonly [number, number, number]|null,',
            '}> = [']
  for key, token in tokens['spaceColor']:
    value = token['value']
    rgb = 'null' if value is None else '[%d, %d, %d]' % tuple(value)
    lines.append("  {key: '%s', rgb: %s}," % (key, rgb))
  lines.append('];')
  return '\n'.join(lines) + '\n'


def kotlin(tokens: dict) -> str:
  lines = ['// ' + line for line in LICENSE_LINES]
  lines += ['', '// ' + NOTICE, '', 'package it.cipi1965.compass.ui', '',
            '/** Compass\'s design tokens, as plain numbers: radii in dp,',
            ' * colors as ARGB ints. */',
            'object CompassTokens {', '    object Radius {']
  for key, token in tokens['radius']:
    if description := _description(token):
      lines.append('        /** %s */' % description)
    lines.append('        const val %s: Int = %d' %
                 (key.upper(), token['value']))
  lines += ['    }', '',
            '    /** The space colors that are colors (grey is none), in the'
            ' color menu\'s order. */',
            '    object SpaceColor {']
  for key, token in tokens['spaceColor']:
    if token['value'] is not None:
      lines.append('        const val %s: Int = 0xFF%s.toInt()' %
                   (key.upper(), _hex(token['value']).upper()))
  lines += ['    }', '}']
  return '\n'.join(lines) + '\n'


def swift(tokens: dict) -> str:
  lines = ['// ' + line for line in LICENSE_LINES]
  lines += ['', '// ' + NOTICE, '',
            "/// Compass's design tokens: radii in points, colors as",
            '/// (red, green, blue) bytes.',
            'public enum CompassTokens {', '  public enum Radius {']
  for key, token in tokens['radius']:
    if description := _description(token):
      lines.append('    /// %s' % description)
    lines.append('    public static let %s: Double = %d' %
                 (key, token['value']))
  lines += ['  }', '',
            '  /// The space colors that are colors (grey is none), in the color',
            "  /// menu's order.",
            '  public enum SpaceColor {']
  for key, token in tokens['spaceColor']:
    if token['value'] is not None:
      lines.append(
          '    public static let %s: (red: UInt8, green: UInt8, blue: UInt8)'
          ' = (%d, %d, %d)' % (key, *token['value']))
  lines += ['  }', '}']
  return '\n'.join(lines) + '\n'


# Paths are relative to generated/.
OUTPUTS = {
    'css/compass_tokens.css': css,
    'cpp/compass_ui/tokens.h': cpp,
    'ts/compass_tokens.ts': ts,
    'kotlin/it/cipi1965/compass/ui/CompassTokens.kt': kotlin,
    'swift/CompassTokens/CompassTokens.swift': swift,
}


def render(text: str) -> dict[str, str]:
  tokens = load(text)
  return {path: write(tokens) for path, write in OUTPUTS.items()}


def main(argv: list[str]) -> int:
  parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
  parser.add_argument('--check', action='store_true',
                      help='fail if generated/ is out of date')
  args = parser.parse_args(argv)
  try:
    files = render(TOKENS.read_text())
  except (TokenError, json.JSONDecodeError) as e:
    print('tokens/tokens.json: %s' % e, file=sys.stderr)
    return 1
  stale = [path for path, text in files.items()
           if not (GENERATED / path).exists() or
           (GENERATED / path).read_text() != text]
  if args.check:
    for path in stale:
      print('out of date: generated/%s' % path, file=sys.stderr)
    if stale:
      print('run tools/generate.py and commit generated/', file=sys.stderr)
    return 1 if stale else 0
  for path in stale:
    target = GENERATED / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(files[path])
    print('wrote generated/%s' % path)
  return 0


if __name__ == '__main__':
  sys.exit(main(sys.argv[1:]))
