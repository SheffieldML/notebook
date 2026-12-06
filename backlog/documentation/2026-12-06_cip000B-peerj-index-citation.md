---
id: "2026-12-06_cip000B-peerj-index-citation"
title: "Cite PeerJ periodic paper clearly in compbio/index.ipynb"
status: "Completed"
priority: "High"
created: "2026-12-06"
last_updated: "2026-12-06"
category: "documentation"
related_cips: ["000B"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- compbio
- periodic
- peerj
- documentation
---

# Task: PeerJ citation on periodic index entries

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

CIP-000B Phase 1 index polish: replace bare “Periodic kernels — Figure 1/2/3”
listings in `compbio/index.ipynb` with a clear PeerJ citation block (title,
authors, DOI https://doi.org/10.7717/peerj-cs.50) that still links each
supplement notebook (and keeps Colab badges).

Optional follow-through (not required to close this task): mirror the same
listing in `lawrennd/notebook/compbio/index.ipynb` when that tree is synced.

## Acceptance Criteria

- [x] SheffieldML `compbio/index.ipynb` names the PeerJ paper and DOI
- [x] All three `periodic/figure{1,2,3}.ipynb` links (with Colab badges) remain
- [x] Wording distinguishes archival figure notebooks from any Phase 2
      consolidated notebook once that exists

## Implementation Notes

Paper: Durrande, Hensman, Rattray & Lawrence (2016), PeerJ Computer Science
2:e50.

## Related

- CIP: 000B
- Files: `compbio/index.ipynb`

## Progress Updates

### 2026-12-06

Task created (Ready) with CIP-000B acceptance.

### 2026-12-06 (later)

Completed: PeerJ title/authors/DOI block in `compbio/index.ipynb` with descriptive figure links and Colab badges retained.
