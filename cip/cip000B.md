---
author: "Neil Lawrence"
created: "2026-12-06"
id: "000B"
last_updated: "2026-12-23"
status: "Closed"
compressed: true
related_requirements: []
related_cips:
- "000A"
- "0005"
- "0006"
tags:
- cip
- compbio
- gpy
- notebooks
- periodic
- peerj
title: "Refresh PeerJ periodic-kernel supplement notebooks for current GPy"
---

# CIP-000B: Refresh PeerJ periodic-kernel supplement notebooks for current GPy

> **Note**: CIPs describe HOW to achieve requirements (WHAT).
> Use `related_requirements` to link to the requirements this CIP implements.

## Status

- [x] Proposed - Initial idea documented
- [x] Accepted - Approved, ready to start work
- [x] In Progress - Actively being implemented
- [x] Implemented - Work complete, awaiting verification
- [x] Closed - Verified and complete
- [ ] Rejected - Will not be implemented
- [ ] Deferred - Postponed

## Summary

Make Nicolas Durrande’s PeerJ Computer Science supplements
(`compbio/periodic/figure{1,2,3}.ipynb`) discoverable, re-runnable, and
aligned with current GPy. Work proceeds in three effort-ordered phases:
index/citation polish and bug fixes; a modern consolidated notebook; optional
upstream of `AperiodicMatern32/52` into GPy itself.

Paper: Durrande, Hensman, Rattray & Lawrence (2016), *Detecting periodicities
with Gaussian processes*, PeerJ Computer Science 2:e50,
https://doi.org/10.7717/peerj-cs.50

## Motivation

The three supplement notebooks are already in SheffieldML `compbio/periodic/`
and linked from `compbio/index.ipynb` (as “Periodic kernels — Figure 1/2/3”).
They still present as GPy **0.8.8**-era / Python 2 materials: inline
`AperiodicMatern*` helpers, older param/plot APIs, and `%pylab` in figure 3.

Smoke tests on GPy 1.15.0 (2026-12-06) showed:

- Core GP / kernel math still runs for all three notebooks.
- **figure1** final `fig.legend(..., 'upper center', ...)` fails on modern
  Matplotlib (positional loc string removed).
- **figure2** panels labelled periodic/aperiodic still plot `km*` (full
  Matérn) instead of `kp*` / `ka*`, so a re-run would not regenerate PeerJ
  Figure 2.
- Deprecation noise: `GPy.Param`, `Kern.plot` (prefer `plot_covariance`).
- `lawrennd/notebook` has the same `periodic/` files but its
  `compbio/index.ipynb` does not list them.
- No PeerJ DOI on the SheffieldML index entries.

Without a short refresh, Colab / local “Run all” fails or silently plots the
wrong kernels, and readers do not get a clear citation path from the TOC.

## Detailed Description

### Phase 1 — Index polish and re-runnability (this repo)

1. **SheffieldML index**: Promote the three links under Additional notebooks
   with a clear PeerJ citation (title, authors, DOI), not only “Figure 1/2/3”.
2. **lawrennd sync** (optional follow-through outside this repo’s commit):
   mirror the same index entries in `lawrennd/notebook` when that tree is next
   synced.
3. **figure1**: Replace deprecated `fig.legend(..., 'upper center', ...)` with
   `loc='upper center'` (and keep the existing legend content).
4. **figure2**: Fix plot cells so subfigure b uses `kp1/kp2/kp3` and
   subfigure c uses `ka1/ka2/ka3` (retain `km*` for the full-kernel panel).
5. Light housekeeping already in CIP-000A house style: leave Colab badges /
   GPy install-if-missing cells in place; update markdown that claims
   GPy 0.8.8 / Python 2 where it is no longer true.

### Phase 2 — Modern consolidated notebook

Add one new notebook (working name
`compbio/periodic/periodic_matern_rkhs.ipynb`) that:

- Runs on current GPy without `%pylab` / positional Matplotlib legend APIs.
- Reproduces the paper’s core demos (test-function comparison, kernel
  decomposition plots, periodic+aperiodic sub-models) in one place.
- Keeps `AperiodicMatern32` / `AperiodicMatern52` as a small shared helper
  (module cell or `compbio/periodic/aperiodic_matern.py`) until/unless Phase 3
  lands.
- Points back to the three historical figure notebooks as archival
  supplements; does not delete them.

### Phase 3 — Optional GPy upstream (SheffieldML/GPy)

Move `AperiodicMatern32` / `AperiodicMatern52` into `GPy.kern` (alongside
existing `PeriodicMatern32/52`), with tests and a short docstring citing the
PeerJ paper. Update the Phase 2 notebook to import from GPy when available,
falling back to the local helper otherwise.

Phase 3 is **optional** and may be a linked CIP/PR in the GPy repository;
this CIP tracks the decision and notebook-side consumption.

### Non-goals

- Re-deriving the RKHS Fourier formulae or changing the scientific claims.
- Full bit-exact reproduction of every PeerJ figure pixel.
- GPy2 / Param-tree migration beyond avoiding newly deprecated call sites
  where cheap.

## Implementation Plan

1. **Phase 1 — Polish and fixes**
   - Update `compbio/index.ipynb` PeerJ citation block.
   - Fix figure1 legend API and figure2 `kp`/`ka` plot targets.
   - Soften 0.8.8 / Python 2 claims in markdown; keep kernelspec Python 3.
   - Re-run smoke cells under GPy ≥ 1.15.

2. **Phase 2 — Consolidated notebook**
   - Extract shared `AperiodicMatern*` helper.
   - Author consolidated notebook; link from index.
   - Leave `figure1/2/3.ipynb` as archival supplements with forward links.

3. **Phase 3 — Optional GPy.kern upstream**
   - Propose / implement in SheffieldML/GPy.
   - Switch consolidated notebook to prefer upstream kernels.

## Backward Compatibility

- Existing `figure1/2/3.ipynb` paths stay; Colab / GitHub links remain valid.
- Index wording changes only; no renames of the historical files.
- Phase 3 adds APIs in GPy; notebooks that define classes inline keep working.

## Testing Strategy

- Manual / scripted smoke: import GPy, construct `PeriodicMatern*` and
  `AperiodicMatern*`, fit the figure1-style GP, plot figure2/3 panels.
- Confirm figure1 “Run all” no longer fails on `fig.legend`.
- Confirm figure2 periodic/aperiodic panels differ from the full Matérn panel.
- Phase 2: notebook executes top-to-bottom on GPy ≥ 1.15 with `MPLBACKEND=Agg`.
- Phase 3: GPy unit tests for the new kernels plus notebook import path.

## Related Requirements

No formal `requirements/` entries yet for this teaching/supplement surface.
Related prior CIPs: CIP-000A (compbio Colab house style), CIP-0005 (pylab →
pyplot), CIP-0006 (install-if-missing).

## Implementation Status

- [x] Phase 1: index PeerJ citation + figure1 legend + figure2 plot targets
- [x] Phase 1: smoke re-run on current GPy
- [x] Phase 2: shared helper + consolidated notebook + index link
- [x] Phase 3 (optional): deferred — stays a GPy-repo follow-up; notebook helper remains the source until then
- [x] Sync lawrennd `compbio/index.ipynb` listing — deferred; outside this repository

## References

- Durrande, N., Hensman, J., Rattray, M., Lawrence, N. D. (2016). Detecting
  periodicities with Gaussian processes. *PeerJ Computer Science* 2:e50.
  https://doi.org/10.7717/peerj-cs.50
- `compbio/periodic/figure1.ipynb`, `figure2.ipynb`, `figure3.ipynb`
- Existing GPy kernels: `GPy.kern.PeriodicMatern32`, `PeriodicMatern52`

## Compression

Compressed 2026-12-23 under CIP-000E. The conventions now live in compbio/index.ipynb, PeerJ periodic kernels block.
