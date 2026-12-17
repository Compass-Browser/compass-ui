// Copyright 2026 The Compass Authors. All rights reserved.
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

package it.cipi1965.compass.ui

import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.material3.BottomSheetDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.Color

/**
 * A Material bottom sheet (ModalBottomSheet), open or hidden: scrim, drag handle, swipe down and
 * back to close, predictive back. It slides away when [open] turns false too, not only on the
 * user's dismiss, and opening it again while it slides away brings it back.
 * [windowInsets]: what the content keeps clear of; `WindowInsets(0, 0, 0, 0)` puts it under the
 * navigation bar (it then pads itself), for a tinted sheet.
 */
// Stable Compose (what CI builds against) has only rememberModalBottomSheetState and
// BottomSheetDefaults.windowInsets; the Material 3 snapshot Chromium ships (1.6) deprecates them
// for rememberBottomSheetState and modalWindowInsets, and Chromium builds with warnings as errors.
// Move to those once a stable release has them.
@Suppress("DEPRECATION")
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ModalSheet(
    open: Boolean,
    onDismiss: () -> Unit,
    containerColor: Color = MaterialTheme.colorScheme.surfaceContainerLow,
    dragHandle: Boolean = true,
    windowInsets: @Composable () -> WindowInsets = { BottomSheetDefaults.windowInsets },
    content: @Composable ColumnScope.() -> Unit,
) {
    // Hidden or expanded, never half open.
    val sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true)
    var shown by remember { mutableStateOf(false) }
    LaunchedEffect(open) {
        if (open) {
            // Opened again while it was sliding away.
            if (shown) sheetState.show() else shown = true
        } else if (shown) {
            sheetState.hide()
            shown = false
        }
    }
    if (!shown) return
    val handle: (@Composable () -> Unit)? = if (dragHandle) { { BottomSheetDefaults.DragHandle() } } else null
    ModalBottomSheet(
        onDismissRequest = onDismiss,
        sheetState = sheetState,
        containerColor = containerColor,
        dragHandle = handle,
        contentWindowInsets = windowInsets,
        content = content,
    )
}
