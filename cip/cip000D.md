---
author: "Neil Lawrence"
created: "2026-12-15"
id: "000D"
last_updated: "2026-12-16"
status: "Implemented"
compressed: false
related_requirements: []
related_cips:
- "0007"
- "0009"
tags:
- cip
- gpc
- notebooks
- deepgp
- aistats-2013
- colab
title: "GPc notebook: Damianou & Lawrence 2013 toy hierarchy"
---

# CIP-000D: GPc notebook — Damianou & Lawrence 2013 toy hierarchy

> CIPs describe HOW. The library model this notebook needs is **GPc**
> [CIP-0065](https://github.com/SheffieldML/GPc/blob/main/cip/cip0065.md) /
> [REQ-0028](https://github.com/SheffieldML/GPc/blob/main/requirements/req0028_collapsed-deep-gp-lvm.md)
> (merged #270). This CIP owns only the SheffieldML/notebook share surface.

## Status

- [x] Proposed - Initial idea documented
- [x] Accepted - Approved, ready to start work
- [x] In Progress - Actively being implemented
- [x] Implemented - Work complete, awaiting verification
- [ ] Closed - Verified and complete
- [ ] Rejected - Will not be implemented
- [ ] Deferred - Was blocked on GPc CIP-0065; unblocked 2026-12-16 after #270

## Summary

Add a GPc tutorial notebook that recreates Damianou & Lawrence (AISTATS 2013)
§4.1 fig. 2: load the Matlab toy hierarchy, fit `gpc.models.DeepGPLVM`, plot
dominant ARD dimensions against true latents, and report linear \(R^2\) versus
stacked PCA (and Isomap when sklearn is present).

**Data.** `pods` does not ship this file. The notebook downloads
`hgplvmSampleDataTr1.mat` from
[SheffieldML/deepGP](https://github.com/SheffieldML/deepGP) when absent:

`https://raw.githubusercontent.com/SheffieldML/deepGP/master/deepGP/matlab/hgplvmSampleDataTr1.mat`

## Motivation

GPc CIP-0065 delivers the collapsed deep GP-LVM in the library. Users still need
a Colab-friendly walkthrough beside `deepgp_sinc.ipynb` (supervised DSVI).

## Detailed Description

### Notebook

| Item | Spec |
|---|---|
| Path | `GPc/damianou2013_toy_hierarchy.ipynb` |
| Model | `gpc.models.DeepGPLVM` |
| Setup | Ensure `DeepGPLVM` (PyPI when available; else note editable / main); fetch `.mat`; `scipy.io.loadmat` |
| Body | Truth plots → staged fit → recovery → stacked PCA → optional Isomap → \(R^2\) |
| Index | Link from `GPc/index.ipynb`; contrast with `deepgp_sinc.ipynb` |
| CI | `SKIP_UNTIL_FEATURE` → `gpc.models.DeepGPLVM` until the pinned GPyc wheel ships it; `DGP_FAST=1` for short iters |

### Download policy

1. Prefer `GPc/data/hgplvmSampleDataTr1.mat` next to the notebook tree.
2. Else `urlretrieve` the raw GitHub URL above.
3. Fail loudly if keys `YA`, `YB`, `XA`, `XB`, `X2` are missing.

Do not vendor the binary into this git repo.

## Implementation Plan

1. ~~Wait for GPc CIP-0065~~ (#270 merged).
2. Add notebook + Colab badge + mat download.
3. Wire `GPc/index.ipynb`, `GPc/README.md`, tutorial runner skip-until-feature.
4. Smoke locally when an editable GPc with `DeepGPLVM` is available.

## Backward Compatibility

New notebook only.

## Testing Strategy

- Local: fetch `.mat`, short fit under `DGP_FAST=1`, finite \(R^2\).
- CI: skip until `gpc.models.DeepGPLVM` exists on the pinned wheel.

## Related

- GPc [CIP-0065](https://github.com/SheffieldML/GPc/blob/main/cip/cip0065.md) / [REQ-0028](https://github.com/SheffieldML/GPc/blob/main/requirements/req0028_collapsed-deep-gp-lvm.md)
- [CIP-0007](./cip0007.md)
- Paper: https://proceedings.mlr.press/v31/damianou13a.html

## Implementation Status

- [x] Unblock after GPc #270
- [x] Notebook + mat download
- [x] Index / README / runner
- [x] CI skip-until-feature wired
- [x] Local smoke with editable GPc (`DeepGPLVM`, `DGP_FAST=1`)
