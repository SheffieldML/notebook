---
id: "2026-12-03_gpc-inla-vs-hmc-a13"
title: "Enable GPc inla_vs_hmc_poisson once gpc 0.1.0a13 lands"
status: "Ready"
priority: "High"
created: "2026-12-03"
last_updated: "2026-12-23"
category: "features"
related_cips: ["0009", "0007"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- gpc
- tutorials
- inla
- a13
---

# Task: Enable GPc inla_vs_hmc_poisson once gpc 0.1.0a13 lands

## Description

`GPc/inla_vs_hmc_poisson.ipynb` is the twin of `GPy/inla_vs_hmc_poisson.ipynb`. It targets **`gpc>=0.1.0a13`**: `gpc.inference.INLAHyperparameters` (GPc CIP-0044 Phase 5) and path `fix`/`unfix`. The tutorial runner skips it until `INLAHyperparameters` is importable so CI can stay on `a12`.

## Acceptance Criteria

- [ ] TestPyPI publishes `gpc>=0.1.0a13` with `INLAHyperparameters` and `Model.fix` / `unfix`
- [ ] Notebook executes under `scripts/run_gpc_tutorials.py` (no skip)
- [ ] `.github/workflows/gpc-tutorials.yml` pin bumped to `a13` (or later)
- [ ] COMPARISON Wave 5 updated from draft → reviewed; index pin blurb current

## Implementation Notes

Façade contract assumed by the notebook (align Phase 5 to this or adjust the notebook):

- `gpc.inference.INLAHyperparameters(m).fit()` with `design_used`, `weights`, `u_star`, `U`, `hessian`, `hyperparameter_summary()`, `predict_noiseless`
- Prefer natural-unit design via `theta` or `param_values()`; else unconstrained `U` + `set_optimizer_array`
- Optional `hmc(..., mass_matrix=inla.hessian)` for GPy-like mass

## Related

- GPc CIP-0044 Phase 5
- GPc backlog: Python `fix`/`unfix` by path
- Notebook: `GPc/inla_vs_hmc_poisson.ipynb`

## Progress Updates

### 2026-12-03

Notebook drafted on branch `gpc-inla-vs-hmc-a13`; CI skip wired.

### 2026-12-23

Checked `GPyc==0.1.1` (current CI pin): `gpc.inference.INLAHyperparameters`
is still absent, so the notebook stays skipped. Unskip when a GPyc release
exposes it; the runner picks it up automatically through `SKIP_UNTIL_FEATURE`.
