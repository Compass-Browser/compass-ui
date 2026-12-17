// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// Generated from tokens/tokens.json by tools/generate.py: do not edit.

#ifndef COMPASS_UI_TOKENS_H_
#define COMPASS_UI_TOKENS_H_

#include <cstdint>

namespace compass_ui {

namespace radius {
// Keycaps, badges, checkboxes, small buttons (24 px or less) inside a control.
inline constexpr int kXs = 4;
// Buttons, fields, selects, rows, menu items, icon buttons, controls under about 40 px high.
inline constexpr int kSm = 8;
// Cards, groups, popups, menus, tabs, favorites, toasts, tiles, segmented-control tracks.
inline constexpr int kMd = 12;
// Windows, large dialogs and cards.
inline constexpr int kLg = 20;
// Pills, switches, avatars, round buttons: half the height, whatever it is.
inline constexpr int kFull = 999;
}  // namespace radius

struct Rgb {
  uint8_t r;
  uint8_t g;
  uint8_t b;
};

// The space colors that are colors (grey is none).
namespace space_color {
inline constexpr Rgb kBlue{59, 130, 246};
inline constexpr Rgb kPurple{139, 92, 246};
inline constexpr Rgb kPink{236, 72, 153};
inline constexpr Rgb kRed{239, 68, 68};
inline constexpr Rgb kOrange{249, 115, 22};
inline constexpr Rgb kYellow{234, 179, 8};
inline constexpr Rgb kGreen{34, 197, 94};
}  // namespace space_color

}  // namespace compass_ui

#endif  // COMPASS_UI_TOKENS_H_
