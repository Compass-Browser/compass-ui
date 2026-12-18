// Copyright 2026 The Compass Authors. All rights reserved.
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// The kit is SwiftUI on iOS; elsewhere (CI's Linux) the module is empty.
#if canImport(SwiftUI) && canImport(UIKit)
import SwiftUI

/// A rounded card (`cardGlass`, frosted), its rows split by hairlines. Each `CardRow` draws
/// a hairline on its top edge; the card hides the first one.
public struct CardGroup<Content: View>: View {
  private let content: Content

  public init(@ViewBuilder content: () -> Content) {
    self.content = content()
  }

  public var body: some View {
    VStack(spacing: 0) { content }
      .padding(.top, -1)
      .cardGlass(in: CardDefaults.shape, frosted: true)
      .clipShape(CardDefaults.shape)
  }
}

/// A small uppercase title over a `CardGroup`.
public struct CardSection<Content: View>: View {
  private let title: String
  private let content: Content

  public init(_ title: String, @ViewBuilder content: () -> Content) {
    self.title = title
    self.content = content()
  }

  public var body: some View {
    VStack(alignment: .leading, spacing: 6) {
      Text(title.uppercased())
        .font(.system(size: 12, weight: .semibold))
        .tracking(0.4)
        .opacity(0.55)
        .lineLimit(1)
        .padding(.leading, 6)
      CardGroup { content }
    }
    .padding(.top, 10)
  }
}

/// A card's row: a leading icon (a 32-point tile), a title over a dimmed
/// subtitle, and an optional trailing hint of what tapping does.
public struct CardRow<Leading: View, Trailing: View>: View {
  private let title: String
  private let subtitle: String
  private let action: () -> Void
  private let icon: Leading
  private let trailing: Trailing

  public init(
    title: String,
    subtitle: String,
    action: @escaping () -> Void,
    @ViewBuilder icon: () -> Leading,
    @ViewBuilder trailing: () -> Trailing
  ) {
    self.title = title
    self.subtitle = subtitle
    self.action = action
    self.icon = icon()
    self.trailing = trailing()
  }

  public var body: some View {
    Button(action: action) {
      HStack(spacing: 12) {
        icon
        VStack(alignment: .leading, spacing: 1) {
          Text(title).font(.system(size: 16, weight: .medium)).lineLimit(1)
          Text(subtitle).font(.footnote).foregroundStyle(.secondary).lineLimit(1)
        }
        Spacer(minLength: 4)
        trailing
          .font(.system(size: 13, weight: .semibold))
          .foregroundStyle(.tertiary)
      }
      .padding(.horizontal, 12)
      .frame(minHeight: CardDefaults.rowHeight)
      .contentShape(Rectangle())
    }
    .overlay(alignment: .top) {
      Rectangle().fill(.separator).frame(height: 1 / 3).padding(.leading, 56)
    }
    .buttonStyle(RowPressStyle())
  }
}

extension CardRow where Trailing == EmptyView {
  /// A row without a trailing hint.
  public init(
    title: String,
    subtitle: String,
    action: @escaping () -> Void,
    @ViewBuilder icon: () -> Leading
  ) {
    self.init(title: title, subtitle: subtitle, action: action, icon: icon) { EmptyView() }
  }
}

/// Rows dim slightly while pressed, without the system tint.
public struct RowPressStyle: ButtonStyle {
  public init() {}

  public func makeBody(configuration: Configuration) -> some View {
    configuration.label
      .foregroundStyle(.primary)
      .background(Color.primary.opacity(configuration.isPressed ? 0.08 : 0))
  }
}

public enum CardDefaults {
  public static let shape = RoundedRectangle(cornerRadius: 16, style: .continuous)
  public static let rowHeight: CGFloat = 56
  /// The cards' fill over a tinted backdrop.
  public static let fill = Color(.secondarySystemGroupedBackground).opacity(0.82)
}

extension View {
  /// A card or control over a tinted backdrop (a sheet's tiles and
  /// buttons, a search field, `CardGroup`): Liquid Glass from iOS 26,
  /// refracting the tint; `CardDefaults.fill` before.
  /// `interactive`: buttons, the glass reacting under the finger.
  /// `frosted`: cards of text rows, a little more solid to read on.
  @ViewBuilder public func cardGlass<S: Shape>(
    in shape: S, interactive: Bool = false, frosted: Bool = false
  ) -> some View {
    if #available(iOS 26.0, *) {
      let glass: Glass =
        frosted ? .regular.tint(Color(.systemBackground).opacity(0.35)) : .regular
      glassEffect(glass.interactive(interactive), in: shape)
    } else {
      background(CardDefaults.fill, in: shape)
    }
  }

  /// The source of a zoom transition (iOS 18 and later), its corners
  /// `cornerRadius` round (a capsule: half its height); nothing without a
  /// namespace or before.
  @ViewBuilder public func zoomSource(
    _ id: String, in namespace: Namespace.ID?, cornerRadius: CGFloat
  ) -> some View {
    if #available(iOS 18.0, *), let namespace {
      matchedTransitionSource(id: id, in: namespace) {
        $0.clipShape(RoundedRectangle(cornerRadius: cornerRadius, style: .continuous))
      }
    } else {
      self
    }
  }

  /// A sheet that zooms out of `zoomSource(id)` (iOS 18 and later); the
  /// usual slide up without a namespace or before.
  @ViewBuilder public func zoomTransition(_ id: String, in namespace: Namespace.ID?) -> some View {
    if #available(iOS 18.0, *), let namespace {
      navigationTransition(.zoom(sourceID: id, in: namespace))
    } else {
      self
    }
  }
}
#endif
