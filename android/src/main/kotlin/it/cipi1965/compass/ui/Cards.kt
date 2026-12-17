// Copyright 2026 The Compass Authors. All rights reserved.
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

package it.cipi1965.compass.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp

/** A rounded group of rows on a tonal fill (iOS: Theme.swift's Card). */
@Composable
fun CardGroup(modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit) {
    Column(
        modifier.fillMaxWidth().clip(CardDefaults.Shape).background(CardDefaults.fill()),
        content = content,
    )
}

/** A [CardGroup] under its section title, in Material's style (titleSmall, primary). */
@Composable
fun CardSection(title: String, modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit) {
    Column(modifier.fillMaxWidth().padding(top = 16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text(
            title,
            style = MaterialTheme.typography.titleSmall,
            color = MaterialTheme.colorScheme.primary,
            maxLines = 1,
            modifier = Modifier.padding(start = 16.dp),
        )
        CardGroup(content = content)
    }
}

/**
 * A card's row, as a Material list item: a leading [icon], a headline, optional supporting
 * text, an optional [trailing] item, the whole row a click target.
 */
@Composable
fun CardRow(
    title: String,
    subtitle: String = "",
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    trailing: (@Composable () -> Unit)? = null,
    icon: @Composable () -> Unit,
) {
    Row(
        modifier.fillMaxWidth()
            .heightIn(min = if (subtitle.isEmpty()) CardDefaults.OneLineHeight else CardDefaults.TwoLineHeight)
            .clickable(onClick = onClick)
            .padding(CardDefaults.RowPadding),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        icon()
        Column(Modifier.weight(1f)) {
            // Colors of their own: outside a Surface, LocalContentColor is black.
            Text(
                title,
                style = MaterialTheme.typography.bodyLarge,
                color = MaterialTheme.colorScheme.onSurface,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
            if (subtitle.isNotEmpty()) {
                Text(
                    subtitle,
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            }
        }
        trailing?.invoke()
    }
}

/** A list item's leading icon, in Material's style: the glyph alone, in onSurfaceVariant. */
@Composable
fun ListIcon(painter: Painter, modifier: Modifier = Modifier, contentDescription: String? = null) {
    Box(modifier.size(40.dp), contentAlignment = Alignment.Center) {
        Icon(
            painter,
            contentDescription = contentDescription,
            tint = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.size(24.dp),
        )
    }
}

object CardDefaults {
    val Shape: Shape = RoundedCornerShape(24.dp)
    val OneLineHeight = 56.dp
    val TwoLineHeight = 72.dp
    val RowPadding = PaddingValues(horizontal = 16.dp, vertical = 8.dp)

    /** Cards and tonal buttons on a sheet. */
    @Composable
    fun fill(): Color = MaterialTheme.colorScheme.surfaceContainerHigh
}
