---
id: "2026-12-03_compbio-tfa-coregion-colab-data"
title: "Replace TFA_with_Coregion-1 absolute paths for Colab"
status: "Proposed"
priority: "Low"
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
---

# Task: Make TFA_with_Coregion-1 Colab-runnable

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

CIP-000A converted `compbio/TFA_with_Coregion-1.ipynb` from nbformat 3 to 4 and
added a Colab badge plus a “not Colab-runnable” note. The notebook still loads
`/users/suraalrashid/expression.npy` (and related local arrays). Replace those
paths with pods / `GPy.util.datasets` / checked-in sample data, then list it on
`compbio/index.ipynb` if it becomes a public demo.

## Acceptance Criteria

- [ ] No absolute user-home data paths
- [ ] Notebook runs on Colab after CIP-000A bootstrap (or documents a small sample)
- [ ] Index entry added only if the notebook is intended as a public demo

## Implementation Notes

May overlap scientifically with `transcriptionFactorActivities.ipynb`; consider
whether to keep this file or fold useful cells into that notebook.

## Related

- CIP: 000A
- Notebook: `compbio/TFA_with_Coregion-1.ipynb`

## Progress Updates

### 2026-12-03

Task created after CIP-000A implementation (Tier C deferral).
