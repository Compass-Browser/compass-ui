// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

package it.cipi1965.compass.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.selection.toggleable
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.unit.dp

/**
 * A setting that's on or off: its title, an optional line under it, and a switch at the end. The
 * whole row is the switch (one target for touch and for TalkBack), as Material's list items with a
 * switch are.
 */
@Composable
fun SwitchRow(
    title: String,
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
    subtitle: String? = null,
    enabled: Boolean = true,
    contentPadding: PaddingValues = SwitchRowDefaults.ContentPadding,
) {
    Row(
        modifier
            .fillMaxWidth()
            .heightIn(min = if (subtitle != null) SwitchRowDefaults.TwoLineHeight else SwitchRowDefaults.OneLineHeight)
            .toggleable(value = checked, enabled = enabled, role = Role.Switch, onValueChange = onCheckedChange)
            .padding(contentPadding),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Column(Modifier.weight(1f)) {
            Text(title, style = MaterialTheme.typography.bodyLarge)
            if (subtitle != null) {
                Text(subtitle, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
        // The row toggles it: the switch itself takes no input.
        Switch(checked = checked, onCheckedChange = null, enabled = enabled)
    }
}

object SwitchRowDefaults {
    /** In a list: Material's list item padding. Pass PaddingValues(0.dp) where the row's container pads it. */
    val ContentPadding = PaddingValues(horizontal = 16.dp, vertical = 8.dp)
    /** Material's one- and two-line list items. */
    val OneLineHeight = 56.dp
    val TwoLineHeight = 72.dp
}
