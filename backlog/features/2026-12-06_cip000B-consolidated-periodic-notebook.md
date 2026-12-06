---
id: "2026-12-06_cip000B-consolidated-periodic-notebook"
title: "Add modern consolidated PeerJ periodic-kernel notebook on current GPy"
status: "Completed"
priority: "Medium"
created: "2026-12-06"
last_updated: "2026-12-06"
category: "features"
related_cips: ["000B"]
owner: "Neil Lawrence"
dependencies:
- "2026-12-06_cip000B-periodic-rerun-fixes"
- "2026-12-06_cip000B-peerj-index-citation"
tags:
- backlog
- compbio
- periodic
- gpy
- peerj
---

# Task: Consolidated periodic Matérn RKHS notebook

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

CIP-000B Phase 2: add `compbio/periodic/periodic_matern_rkhs.ipynb` (name may
be adjusted) that runs on current GPy and covers the paper’s core demos in one
place. Extract `AperiodicMatern32/52` to a small shared helper used by the new
notebook (and optionally by figure2/3). Keep historical `figure1/2/3.ipynb` as
archival supplements with forward links; link the new notebook from
`compbio/index.ipynb`.

Phase 3 (optional, may land in SheffieldML/GPy): prefer
`GPy.kern.AperiodicMatern*` when upstreamed.

## Acceptance Criteria

- [x] Consolidated notebook runs top-to-bottom on GPy ≥ 1.15 with
      `MPLBACKEND=Agg` (no `%pylab`, no positional Matplotlib legend loc)
- [ ] Shared `AperiodicMatern*` helper exists and is imported by the new
      notebook
- [ ] Index links the new notebook under the PeerJ citation block
- [ ] Historical figure notebooks remain and point readers to the modern
      notebook

## Implementation Notes

Prefer matplotlib.pyplot (CIP-0005). Keep CIP-000A/0006 Colab badge +
install-if-missing cells.

## Related

- CIP: 000B
- Depends on: Phase 1 bugfix and index citation tasks

## Progress Updates

### 2026-12-06

Task created (Ready) with CIP-000B acceptance.

### 2026-12-06 (Phase 2)

Completed: added `aperiodic_matern.py`, `periodic_matern_rkhs.ipynb` (Colab badge + GPy install-if-missing), index link, and forward links from figure1/2/3. Smoke-tested on GPy 1.15.0.
