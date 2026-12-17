// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// Generated from tokens/tokens.json by tools/generate.py: do not edit.

export const RADIUS = {
  xs: 4,
  sm: 8,
  md: 12,
  lg: 20,
  full: 999,
} as const;

// [red, green, blue], or null for no color (grey), in the color
// menu's order.
export const SPACE_COLORS: ReadonlyArray<{
  key: string,
  rgb: readonly [number, number, number]|null,
}> = [
  {key: 'grey', rgb: null},
  {key: 'blue', rgb: [59, 130, 246]},
  {key: 'purple', rgb: [139, 92, 246]},
  {key: 'pink', rgb: [236, 72, 153]},
  {key: 'red', rgb: [239, 68, 68]},
  {key: 'orange', rgb: [249, 115, 22]},
  {key: 'yellow', rgb: [234, 179, 8]},
  {key: 'green', rgb: [34, 197, 94]},
];
