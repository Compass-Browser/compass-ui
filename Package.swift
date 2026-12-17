// swift-tools-version:5.9
// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

import PackageDescription

// The tokens for Swift, and the SwiftUI kit (ios/).
let package = Package(
  name: "CompassUI",
  platforms: [.iOS(.v17), .macOS(.v13)],
  products: [
    .library(name: "CompassTokens", targets: ["CompassTokens"]),
    .library(name: "CompassUI", targets: ["CompassUI"]),
  ],
  targets: [
    .target(name: "CompassTokens", path: "generated/swift/CompassTokens"),
    // SwiftUI on iOS; an empty module where there's no UIKit.
    .target(name: "CompassUI", path: "ios/Sources/CompassUI"),
  ]
)
