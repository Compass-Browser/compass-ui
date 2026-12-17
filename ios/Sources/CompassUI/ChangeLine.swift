// Copyright 2026 The Compass Authors. All rights reserved.
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

#if canImport(SwiftUI) && canImport(UIKit)
import SwiftUI

/// A change made on the user's behalf, as a small line with Undo ("Saved to
/// memory: …"): its icon, the text (struck through once undone), then Undo,
/// or the undone label. The app passes the localized labels.
public struct ChangeLine<Icon: View>: View {
  private let text: String
  private let undone: Bool
  private let undoLabel: String
  private let undoneLabel: String
  private let undo: () -> Void
  private let icon: Icon

  public init(
    _ text: String,
    undone: Bool,
    undoLabel: String,
    undoneLabel: String,
    undo: @escaping () -> Void,
    @ViewBuilder icon: () -> Icon
  ) {
    self.text = text
    self.undone = undone
    self.undoLabel = undoLabel
    self.undoneLabel = undoneLabel
    self.undo = undo
    self.icon = icon()
  }

  public var body: some View {
    HStack(alignment: .firstTextBaseline, spacing: 6) {
      icon
      Text(text)
        .strikethrough(undone)
        .lineLimit(2)
      Spacer(minLength: 0)
      if undone {
        Text(undoneLabel)
      } else {
        Button(undoLabel, action: undo).font(.caption.weight(.medium))
      }
    }
    .font(.caption)
    .foregroundStyle(.secondary)
  }
}
#endif
