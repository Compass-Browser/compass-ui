// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// Generated from tokens/tokens.json by tools/generate.py: do not edit.

/// Compass's design tokens: radii in points, colors as
/// (red, green, blue) bytes.
public enum CompassTokens {
  public enum Radius {
    /// Keycaps, badges, checkboxes, small buttons (24 px or less) inside a control.
    public static let xs: Double = 4
    /// Buttons, fields, selects, rows, menu items, icon buttons, controls under about 40 px high.
    public static let sm: Double = 8
    /// Cards, groups, popups, menus, tabs, favorites, toasts, tiles, segmented-control tracks.
    public static let md: Double = 12
    /// Windows, large dialogs and cards.
    public static let lg: Double = 20
    /// Pills, switches, avatars, round buttons: half the height, whatever it is.
    public static let full: Double = 999
  }

  /// The space colors that are colors (grey is none), in the color
  /// menu's order.
  public enum SpaceColor {
    public static let blue: (red: UInt8, green: UInt8, blue: UInt8) = (59, 130, 246)
    public static let purple: (red: UInt8, green: UInt8, blue: UInt8) = (139, 92, 246)
    public static let pink: (red: UInt8, green: UInt8, blue: UInt8) = (236, 72, 153)
    public static let red: (red: UInt8, green: UInt8, blue: UInt8) = (239, 68, 68)
    public static let orange: (red: UInt8, green: UInt8, blue: UInt8) = (249, 115, 22)
    public static let yellow: (red: UInt8, green: UInt8, blue: UInt8) = (234, 179, 8)
    public static let green: (red: UInt8, green: UInt8, blue: UInt8) = (34, 197, 94)
  }
}
