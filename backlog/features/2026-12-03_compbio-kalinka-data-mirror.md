---
id: "2026-12-03_compbio-kalinka-data-mirror"
title: "Mirror Kalinka CSVs so Hierarchical.ipynb can run on Colab"
status: "In Progress"
priority: "Medium"
created: "2026-12-03"
last_updated: "2026-12-03"
category: "features"
related_cips: ["000A"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- compbio
- colab
- data
---

# Task: Mirror Kalinka data for Hierarchical notebook

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

`compbio/Hierarchical.ipynb` downloads Kalinka CSVs from
`staffwww.dcs.sheffield.ac.uk`, which returned HTTP 403 as of 2026-12-03.
CIP-000A added a Colab badge, GPy bootstrap, and a limitation note. This task
mirrors the CSVs (pods loader and/or `datasets/` in this repo) and updates the
notebook URLs so Colab **Run all** can succeed.

## Acceptance Criteria

- [ ] Kalinka expression + pdata CSVs available without staffwww
- [ ] `Hierarchical.ipynb` loads data on a clean Colab-like environment
- [ ] Limitation markdown from CIP-000A removed or rewritten as resolved

## Implementation Notes

Prefer a `pods.datasets` entry if the files are redistributable; otherwise host
under `datasets/` with an explicit license/source note.

## Related

- CIP: 000A
- Notebook: `compbio/Hierarchical.ipynb`

## Progress Updates

### 2026-12-03

Task created after CIP-000A implementation (Tier C deferral).

### 2026-12-03 (notebook)

`Hierarchical.ipynb` now calls `pods.datasets.kalinka09_mel()` (ods CIP-0006).
Bootstrap installs pods from `lawrennd/ods` git until the loader is on PyPI.
Remaining: publish datasets_mirror pack / merge ods CIP-0006, then mark this task completed.

