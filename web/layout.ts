// Copyright 2026 The Compass Authors
// Use of this source code is governed by a BSD-style license that can be
// found in the LICENSE file.

// A page's rows, in groups (list.css). An element owns rows (its `data-row`
// ids, each a template); the page it's on says which of them show, in which
// groups, under which captions. Rows the element doesn't have are left out:
// a page can lay out several elements' rows, each element in turn.

import {html, nothing} from '//resources/lit/v3_0/lit.rollup.js';
import type {TemplateResult} from '//resources/lit/v3_0/lit.rollup.js';

export interface LayoutRow {
  id: string;
  // An illustration instead of the row's tile (list.css, `.row[data-pic]`):
  // the name of a picture (applyPics()).
  pic?: string;
}

export interface LayoutGroup {
  title?: string;
  rows?: Array<string|LayoutRow>;
  // Instead of rows: one of the element's views ('@clear'), shown in the
  // page as it is, its own groups and captions included.
  embed?: string;
  // A note under the group.
  note?: string;
}

export type RowTemplates = Record<string, () => TemplateResult|typeof nothing>;

function rowId(row: string|LayoutRow): string {
  return typeof row === 'string' ? row : row.id;
}

// The groups of |layout| that have rows in |rows|, with only those rows.
export function renderLayout(
    layout: LayoutGroup[], rows: RowTemplates): TemplateResult[] {
  return layout.flatMap(group => {
    if (group.embed) {
      const view = rows[group.embed];
      return view ? [view() as TemplateResult] : [];
    }
    // A row's template is `nothing` where it doesn't apply (another
    // platform, a choice that hides it).
    const own = (group.rows || []).filter(row => rowId(row) in rows)
                    .map(row => rows[rowId(row)]!())
                    .filter(template => template !== nothing);
    if (!own.length) {
      return [];
    }
    // clang-format off
    return [html`
<section class="row-group">
  ${group.title ? html`<h2 class="group-title">${group.title}</h2>` : nothing}
  <div class="group">${own}</div>
  ${group.note ? html`<p class="group-note">${group.note}</p>` : nothing}
</section>`];
    // clang-format on
  });
}

// The views |layout| embeds ('clear' for '@clear').
export function embeddedViews(layout: LayoutGroup[]): string[] {
  return layout.flatMap(group => group.embed ? [group.embed.slice(1)] : []);
}

// Marks the rows with an illustration (`data-pic`); called after each
// render, since the rows' own templates don't know the page they're on. A
// picture is `<base><name>.svg`, and `<base><name>_dark.svg` in dark mode,
// |base| relative to the page: the URLs are made absolute here, since a
// relative url() in a custom property would resolve against list.css.
export function applyPics(
    root: HTMLElement, layout: LayoutGroup[], base: string) {
  const pics = new Map<string, string>();
  for (const group of layout) {
    for (const row of group.rows || []) {
      if (typeof row !== 'string' && row.pic) {
        pics.set(row.id, row.pic);
      }
    }
  }
  for (const row of root.querySelectorAll<HTMLElement>('.row[data-row]')) {
    const pic = pics.get(row.dataset['row']!);
    const tile = row.querySelector<HTMLElement>(':scope > .tile');
    if (pic) {
      const url = (name: string) => new URL(name, document.baseURI).href;
      row.dataset['pic'] = pic;
      tile?.style.setProperty('--pic', `url("${url(`${base}${pic}.svg`)}")`);
      tile?.style.setProperty(
          '--pic-dark', `url("${url(`${base}${pic}_dark.svg`)}")`);
    } else {
      delete row.dataset['pic'];
      tile?.style.removeProperty('--pic');
      tile?.style.removeProperty('--pic-dark');
    }
  }
}
