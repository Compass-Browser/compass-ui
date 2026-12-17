// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// A kit stylesheet for a page whose controls are in the document (not in a
// Lit element's shadow root): adoptInDocument(getSwitchCss()). Each sheet
// is adopted once, however many elements ask.

import type {CSSResultGroup} from '//resources/lit/v3_0/lit.rollup.js';

function sheetsOf(css: CSSResultGroup): CSSStyleSheet[] {
  if (Array.isArray(css)) {
    return css.flatMap(item => sheetsOf(item));
  }
  const sheet = 'styleSheet' in css ? css.styleSheet : css;
  return sheet ? [sheet] : [];
}

export function adoptInDocument(css: CSSResultGroup) {
  const adopted = document.adoptedStyleSheets;
  const added = sheetsOf(css).filter(sheet => !adopted.includes(sheet));
  if (added.length) {
    document.adoptedStyleSheets = [...adopted, ...added];
  }
}
