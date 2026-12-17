# Copyright 2026 The Compass Authors
# Use of this source code is governed by a BSD-style license that can be
# found in the LICENSE file.

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import generate  # noqa: E402

MINIMAL = {
    'radius': {'$description': 'x', 'sm': {'value': 8}, 'full': {'value': 999}},
    'spaceColor': {'grey': {'value': None}, 'blue': {'value': [59, 130, 246]}},
}


def render(data):
  return generate.render(json.dumps(data))


class GenerateTest(unittest.TestCase):

  def test_generated_is_up_to_date(self):
    self.assertEqual(generate.main(['--check']), 0)

  def test_every_platform_gets_every_token(self):
    files = render(MINIMAL)
    self.assertIn('--radius-sm: 8px;', files['css/compass_tokens.css'])
    self.assertIn('--space-color-blue: rgb(59, 130, 246);',
                  files['css/compass_tokens.css'])
    self.assertIn('inline constexpr int kFull = 999;',
                  files['cpp/compass_ui/tokens.h'])
    self.assertIn('inline constexpr Rgb kBlue{59, 130, 246};',
                  files['cpp/compass_ui/tokens.h'])
    self.assertIn("{key: 'grey', rgb: null},", files['ts/compass_tokens.ts'])
    kotlin = files['kotlin/it/cipi1965/compass/ui/CompassTokens.kt']
    self.assertIn('const val SM: Int = 8', kotlin)
    self.assertIn('const val BLUE: Int = 0xFF3B82F6.toInt()', kotlin)
    swift = files['swift/CompassTokens/CompassTokens.swift']
    self.assertIn('public static let full: Double = 999', swift)
    self.assertIn('= (59, 130, 246)', swift)

  def test_grey_has_no_color(self):
    files = render(MINIMAL)
    self.assertNotIn('grey', files['css/compass_tokens.css'])
    self.assertNotIn('Grey', files['cpp/compass_ui/tokens.h'])

  def test_keeps_the_order(self):
    css = render(MINIMAL)['css/compass_tokens.css']
    self.assertLess(css.index('--radius-sm'), css.index('--radius-full'))

  def test_rejects_bad_tokens(self):
    bad = [
        {**MINIMAL, 'radius': {'sm': {'value': 8.5}}},
        {**MINIMAL, 'radius': {'sm': {'value': -1}}},
        {**MINIMAL, 'radius': {'Sm': {'value': 8}}},
        {**MINIMAL, 'radius': {'sm': 8}},
        {**MINIMAL, 'radius': {}},
        {**MINIMAL, 'spaceColor': {'blue': {'value': [59, 130]}}},
        {**MINIMAL, 'spaceColor': {'blue': {'value': [59, 130, 256]}}},
        {'radius': MINIMAL['radius']},
    ]
    for data in bad:
      with self.subTest(data=data):
        with self.assertRaises(generate.TokenError):
          render(data)


if __name__ == '__main__':
  unittest.main()
