---
id: "2026-12-01_cip0009-sampling-hmc"
title: "CIP-0009: Land GPc sampling_hmc twin (CIP-003B)"
status: "Completed"
priority: "High"
created: "2026-12-01"
last_updated: "2026-12-01"
category: "features"
related_cips: ["0009"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- gpc
- tutorials
- cip0009
---

# Task: CIP-0009: Land GPc sampling_hmc twin (CIP-003B)

## Description

Finish and merge the GPc twin of GPy/sampling_hmc.ipynb. Draft already on PR #43 / branch cip0007-sampling-hmc.

## Acceptance Criteria

- [ ] Notebook exists under `GPc/` with Colab badge and `gpc>=0.1.0a12` install guard
- [ ] Listed in `GPc/index.ipynb` and paired in `GPc/COMPARISON.md`
- [ ] Executes cleanly under `scripts/run_gpc_tutorials.py` / GPc tutorials CI
- [ ] Differences from GPy (objective sign, paths, missing `fix`, etc.) called out in markdown

## Implementation Notes

Prefer cherry-picking or merging the existing draft into cip0009-gpc-parity-wave; pin gpc>=0.1.0a12 (HMC available since a11).

## Related

- CIP: 0009

## Progress Updates

### 2026-12-01

Task created Ready after CIP-0009 acceptance.

### 2026-12-01

Status → Completed during worktree implementation.
