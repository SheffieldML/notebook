---
id: "2026-12-06_cip000B-periodic-rerun-fixes"
title: "Fix PeerJ periodic notebooks so figure1/2 re-run on current GPy/Matplotlib"
status: "Completed"
priority: "High"
created: "2026-12-06"
last_updated: "2026-12-06"
category: "bugs"
related_cips: ["000B"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- compbio
- periodic
- gpy
- matplotlib
---

# Task: Fix periodic figure1/2 re-run failures

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

CIP-000B Phase 1 bugfixes for the PeerJ supplements:

1. `compbio/periodic/figure1.ipynb` — replace
   `fig.legend(..., 'upper center', ...)` with `loc='upper center'` (Matplotlib
   3.x rejects the positional loc string).
2. `compbio/periodic/figure2.ipynb` — plot `kp1/kp2/kp3` for the periodic
   panel and `ka1/ka2/ka3` for the aperiodic panel (currently all three panels
   plot `km*`).
3. Soften markdown that claims GPy 0.8.8 / Python 2 where the notebooks now
   target current GPy.

## Acceptance Criteria

- [x] figure1 completes a top-to-bottom run under GPy ≥ 1.15 / Matplotlib 3.x
- [x] figure2 periodic and aperiodic panels use `kp*` / `ka*` respectively
- [x] Markdown version claims match the intended runtime
- [x] Smoke output checked with `MPLBACKEND=Agg`

## Implementation Notes

Smoke-tested 2026-12-06 on SheffieldML GPy `.venv` (GPy 1.15.0, Matplotlib
3.11.2): compute paths work; only the legend API and wrong plot targets block
a faithful re-run.

## Related

- CIP: 000B
- Files: `compbio/periodic/figure1.ipynb`, `compbio/periodic/figure2.ipynb`

## Progress Updates

### 2026-12-06

Task created (Ready) with CIP-000B acceptance.

### 2026-12-06 (later)

Completed: figure1 `loc=` legend fix; figure2 `kp*`/`ka*` plot panels; GPy 0.8.8 markdown retired; kernelspec → Python 3. Smoke-tested on GPy 1.15.0.
