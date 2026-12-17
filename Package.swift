// swift-tools-version:5.9
// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

import PackageDescription

// The tokens for Swift. The SwiftUI kit (ios/) joins as a second library.
let package = Package(
  name: "CompassUI",
  platforms: [.iOS(.v17), .macOS(.v13)],
  products: [
    .library(name: "CompassTokens", targets: ["CompassTokens"]),
  ],
  targets: [
    .target(name: "CompassTokens", path: "generated/swift/CompassTokens"),
  ]
)
