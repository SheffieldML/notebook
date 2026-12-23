---
author: "Neil Lawrence"
created: "2026-12-23"
id: "000E"
last_updated: "2026-12-23"
status: "In Progress"
compressed: false
related_requirements: []
related_cips:
- "0005"
- "0006"
- "0007"
- "0009"
- "000A"
- "000B"
tags:
- cip
- documentation
- notebooks
- compression
title: "How the notebook repository documents itself"
---

# CIP-000E: How the notebook repository documents itself

> **Note**: CIPs describe HOW to achieve requirements (WHAT).
> Use `related_requirements` to link to the requirements this CIP implements.

## Status

- [x] Proposed - Initial idea documented
- [x] Accepted - Approved, ready to start work (option 1, 2026-12-23)
- [x] In Progress - Actively being implemented
- [ ] Implemented - Work complete, awaiting verification
- [ ] Closed - Verified and complete
- [ ] Rejected - Will not be implemented
- [ ] Deferred - Postponed

## Summary

Decide where the notebook repository's permanent documentation lives, so that closed CIPs can be compressed into it. The repository has no `docs/` tree and no Sphinx build. Its documentation today is the root `README.md`, the per-directory `index.ipynb` files, `GPc/COMPARISON.md`, and the markdown cells inside the notebooks. This CIP says which of those carries which kind of decision, and what a compressed CIP leaves behind.

## Motivation

Three closed CIPs are waiting to be compressed: 0005 (replace `pylab` in the GPy tutorials), 0006 (install GPy from the tutorials when it is missing) and 000B (refresh the PeerJ periodic-kernel supplements). CIP 000A (Colab badges and install-if-missing for `compbio/`) and CIP 0007 and 0009 (GPc tutorial parity) will follow. Each records conventions that a contributor adding a notebook needs to follow, but none of them says where that guidance should end up. Without an answer, compression either does not happen or scatters the conventions across the READMEs of individual directories.

The notebook repository is also unlike GPy and GPc. Its readers are people opening a notebook, not people reading an API reference. Sphinx would be the wrong tool; the conventions need to sit next to the notebooks.

## Detailed Description

The decision is about two kinds of content.

**Conventions that apply to every notebook** — for example Colab badge, install-if-missing cell, `matplotlib.pyplot` rather than `pylab`, outputs stripped on commit, no silent CI skips. These are rules a contributor follows. Proposed home: a short "Contributing a notebook" section of the root `README.md`, with the CI scripts (`scripts/run_gpy_tutorials.py`, `scripts/run_gpc_tutorials.py`) remaining the executable statement of the rules.

**Facts about a particular group of notebooks** — which GPy tutorials have GPc twins, how the supplements relate to the published paper, which datasets are mirrored. Proposed home: the `index.ipynb` of that directory, and `GPc/COMPARISON.md` for the GPy/GPc pairing, which `scripts/compare_gpc_gpy_notebooks.py` already maintains.

Design history stays in the CIP. A compressed CIP gets `compressed: true` and one line naming the section of the README or index that now carries its conventions.

### Options considered

1. **README plus index notebooks (proposed).** No new infrastructure. Conventions are visible on the GitHub front page and the facts sit beside the notebooks they describe. The cost is that the README grows; a "Contributing a notebook" section of about a page should cope.
2. **A `docs/` directory of markdown files.** Gives each topic a page, but adds a place to look that readers of notebooks do not visit, and nothing would check that it stays current.
3. **Sphinx or Jupyter Book.** Provides search and a rendered site. It adds a build, a hosting decision and a maintenance cost for a repository whose notebooks already render on GitHub and nbviewer. Not justified at present.
4. **Mark CIPs compressed with no new documentation.** Honest for CIPs whose outcome is only visible in the notebooks themselves (0005, 000B), but leaves the conventions of 0006 and 000A undocumented.

### What each pending CIP would become under option 1

| CIP | Outcome carried by | Notes |
|---|---|---|
| 0005 pylab removal | "Contributing a notebook" in the README | One line: use `matplotlib.pyplot`. |
| 0006 install-if-missing | "Contributing a notebook" in the README | The guard pattern and Colab badge. |
| 000A compbio badges and install guard | Same section | Already the same convention extended to `compbio/`. |
| 000B PeerJ supplements | `compbio/` index notebook | Which supplements, and which published figures they reproduce. |
| 0007, 0009 GPc parity | `GPc/index.ipynb` and `GPc/COMPARISON.md` | Already maintained; compress once those CIPs close. |

## Implementation Plan

1. Review this CIP and choose an option.
2. If option 1 is accepted, draft the "Contributing a notebook" section from the conventions in CIPs 0005, 0006 and 000A and from what the CI scripts enforce.
3. Add the PeerJ supplement note to the `compbio/` index notebook.
4. Mark CIPs 0005, 0006, 000A and 000B `compressed: true`, each with a note naming where its content went.

## Backward Compatibility

No notebook changes. The README gains a section; nothing is removed.

## Testing Strategy

`scripts/validate_vibesafe_structure.py` for the CIP and backlog metadata. A reviewer checks that each convention in the new README section is either enforced by a CI script or stated as a convention only, and says which.

## Related Requirements

None yet. If the repository later wants a requirement such as "notebook conventions are discoverable from the front page", this CIP is the way to meet it.

## Implementation Status

- [x] Option chosen (option 1: README plus index notebooks)
- [x] README "Contributing a notebook" section
- [x] `compbio/` index note for the PeerJ supplements (citation block already present; blank-line rendering fix)
- [x] CIPs 0005, 0006, 000B marked compressed
- [ ] CIP-000A marked compressed (waits for 000A to close)

## References

- [CIP-0005](./cip0005.md), [CIP-0006](./cip0006.md), [CIP-000A](./cip000A.md), [CIP-000B](./cip000B.md)
- [CIP-0007](./cip0007.md), [CIP-0009](./cip0009.md)
- `scripts/run_gpy_tutorials.py`, `scripts/run_gpc_tutorials.py`, `scripts/compare_gpc_gpy_notebooks.py`
