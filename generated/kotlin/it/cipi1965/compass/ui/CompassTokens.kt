// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// Generated from tokens/tokens.json by tools/generate.py: do not edit.

package it.cipi1965.compass.ui

/** Compass's design tokens, as plain numbers: radii in dp,
 * colors as ARGB ints. */
object CompassTokens {
    object Radius {
        /** Keycaps, badges, checkboxes, small buttons (24 px or less) inside a control. */
        const val XS: Int = 4
        /** Buttons, fields, selects, rows, menu items, icon buttons, controls under about 40 px high. */
        const val SM: Int = 8
        /** Cards, groups, popups, menus, tabs, favorites, toasts, tiles, segmented-control tracks. */
        const val MD: Int = 12
        /** Windows, large dialogs and cards. */
        const val LG: Int = 20
        /** Pills, switches, avatars, round buttons: half the height, whatever it is. */
        const val FULL: Int = 999
    }

    /** The space colors that are colors (grey is none), in the color menu's order. */
    object SpaceColor {
        const val BLUE: Int = 0xFF3B82F6.toInt()
        const val PURPLE: Int = 0xFF8B5CF6.toInt()
        const val PINK: Int = 0xFFEC4899.toInt()
        const val RED: Int = 0xFFEF4444.toInt()
        const val ORANGE: Int = 0xFFF97316.toInt()
        const val YELLOW: Int = 0xFFEAB308.toInt()
        const val GREEN: Int = 0xFF22C55E.toInt()
    }
}
