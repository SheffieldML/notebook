---
id: "2026-12-01_cip0009-sparse-classification"
title: "CIP-0009: Sparse classification beat with SparseGPClassification"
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

# Task: CIP-0009: Sparse classification beat with SparseGPClassification

## Description

Add a minimal sparse classification teaching beat (extend basic_classification or new notebook) using SparseGPClassification (CIP-004C).

## Acceptance Criteria

- [ ] Notebook exists under `GPc/` with Colab badge and `gpc>=0.1.0a12` install guard
- [ ] Listed in `GPc/index.ipynb` and paired in `GPc/COMPARISON.md`
- [ ] Executes cleanly under `scripts/run_gpc_tutorials.py` / GPc tutorials CI
- [ ] Differences from GPy (objective sign, paths, missing `fix`, etc.) called out in markdown

## Implementation Notes

Do not claim sparse EP/EPDTC; document boundary vs CIP-0036 defer.

## Related

- CIP: 0009

## Progress Updates

### 2026-12-01

Task created Ready after CIP-0009 acceptance.

### 2026-12-01

Status → Completed during worktree implementation.
