---
id: "2026-12-06_cip000B-upstream-aperiodic-matern"
title: "Optional: upstream AperiodicMatern32/52 into GPy.kern"
status: "Proposed"
priority: "Low"
created: "2026-12-06"
last_updated: "2026-12-23"
category: "features"
related_cips: ["000B"]
owner: "Neil Lawrence"
dependencies:
- "2026-12-06_cip000B-consolidated-periodic-notebook"
tags:
- backlog
- gpy
- kernels
- periodic
- peerj
---

# Task: Upstream AperiodicMatern kernels to GPy

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

CIP-000B Phase 3 (optional): move `AperiodicMatern32` / `AperiodicMatern52`
from the notebook helper into `GPy.kern` beside `PeriodicMatern32/52`, with
tests and a PeerJ citation in the docstring. Update the consolidated notebook
to import from GPy when present.

Implementation lives primarily in SheffieldML/GPy; this task tracks the
notebook-side decision and consumption.

## Acceptance Criteria

- [ ] Kernels available from `GPy.kern` with unit tests
- [ ] Consolidated notebook prefers upstream kernels with local fallback
- [ ] Docstrings cite https://doi.org/10.7717/peerj-cs.50

## Implementation Notes

Deferred with CIP-000B closure (2026-12-07). Phase 2 helper API is stable
(`compbio/periodic/aperiodic_matern.py`, including `load_aperiodic_classes()`).
Upstream into `GPy.kern` is a SheffieldML/GPy change and is out of scope for
closing this notebook CIP.

## Related

- CIP: 000B
- Repo: SheffieldML/GPy

## Progress Updates

### 2026-12-06

Task created (Proposed) as optional Phase 3 under CIP-000B.

### 2026-12-07

Deferred. CIP-000B Phases 1–2 are on `main` and the CIP is closed. This
upstream stays a later GPy task; the notebook helper remains the fallback.

### 2026-12-23

Status set to Proposed (Low): `Deferred` is not a valid backlog status and
failed structure validation. The meaning is unchanged. GPc CIP-0066 Phase 2
adds AperiodicMatern32/52 to GPc for the GPy 1.20 parity matrix; that is the
natural point to revisit a GPy-side upstream.
