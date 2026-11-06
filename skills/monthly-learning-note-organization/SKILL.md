---
name: monthly-learning-note-organization
description: Organize already-summarized monthly learning logs into coherent topic notes without distilling their technical content. Use for recurring learning-note archival and cleanup.
---

# Monthly Learning Note Organization

Move an eligible monthly learning log into the repository's topic-note structure while preserving its technical claims, examples, caveats, and source-level detail.

## Format in learning-notes

For `/Users/ych/ryf/code/learning-notes`, read `YYYY/MM.html` and maintain `topics/*.html` directly, using the existing HTML as the only editable body. Follow the [learning conventions](../../docs/learning-conventions.html), reuse `assets/reading.css`, and update the actual index links. Do not generate Markdown copies of HTML notes or treat the Markdown collaboration entry points as learning logs. In other repositories, follow their native format and organization.

## Workflow

1. Inspect the complete target month and the existing `topics/` notes. Treat the monthly log as the source of truth; process every unarchived entry in it, including entries created earlier in the month.
2. Group entries by their actual subject. Reuse an existing topic when it is a clear fit; otherwise create a narrowly named topic note. Update the repository index when it has a topic-note list.
3. Reorganize for reading rather than chronology. Use heading hierarchy for concepts and sub-concepts; use ordered lists only for true sequences, algorithms, or enumerated alternatives. Use bullet lists for unordered facts. Keep tables, code blocks, diagrams, examples, qualifiers such as “未深入了解”, and comparisons with their related concept.
4. Do not summarize, infer new conclusions, remove technical detail, or silently correct substantive claims. List numbering, heading levels, punctuation, whitespace, and code-block presentation may be normalized when that improves structure.
5. Keep the source monthly log unless the user specifically requests archival removal. This allows a later scheduled run to rescan the entire month and prevents overlooked entries from being lost.

In learning-notes, handle conflicting claims according to [knowledge relations and corrections](../../docs/learning-conventions.html#relations): preserve their sources, conditions, and unresolved differences during organization. Leave substantive corrections to a separate, evidence-backed change; do not manufacture experiments or a completed learning loop to settle them.

## Completion checks

- Confirm each source entry has a topic destination.
- In learning-notes, refresh the HTML catalogs with `python3 scripts/update_reading_indexes.py` after adding notes or changing titles; the script updates navigation only, not learning bodies.
- In learning-notes, run `python3 scripts/check_html.py` for the affected HTML and verify index links. Elsewhere, check the native format and links.
- Preserve unrelated working-tree changes.
