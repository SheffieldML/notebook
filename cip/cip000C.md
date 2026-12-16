---
author: "Neil D. Lawrence"
created: "2026-12-14"
id: "000C"
last_updated: "2026-12-14"
status: "In Progress"
compressed: false
related_requirements: []
related_cips:
- "0007"
- "0009"
tags:
- cip
- gpc
- transcription
- p53
- nips2008
- pods
title: "NIPS 2008 p53 transcriptional regulation notebook (GPc + pods)"
---

# CIP-000C: NIPS 2008 p53 transcriptional regulation notebook (GPc + pods)

## Status

- [x] Proposed - Initial idea documented
- [x] Accepted - Approved, ready to start work
- [x] In Progress - Actively being implemented
- [ ] Implemented - Work complete, awaiting verification
- [ ] Closed - Verified and complete
- [ ] Rejected - Will not be implemented
- [ ] Deferred - Postponed

## Summary

Add `GPc/transcription_p53_nips2008.ipynb` that loads Barenco p53 via
`pods.datasets.barenco_p53` (ods CIP-0007) and runs GPc
`TranscriptionRegulation` + control-variable / kinetic MCMC in the spirit of
Titsias, Lawrence and Rattray (NIPS 2008). Short chains for Colab smoke;
document paper settings (`P=121`, \(5\times10^5\) samples) as a long run.

Cross-repo: GPc [CIP-0063](https://github.com/SheffieldML/GPc/blob/main/cip/cip0063.md)
/ [REQ-0027](https://github.com/SheffieldML/GPc/blob/main/requirements/req0027_nonlinear-latent-force-ode-likelihoods.md);
ods [CIP-0007](https://github.com/lawrennd/ods/blob/main/cip/cip0007.md).

## Motivation

CIP-0063 closed with synthetic `demo_p53`. Teachers and reviewers need an
executable notebook on the published course, using pods rather than hand-copied
mats.

## Detailed Description

### Notebook layout

```
GPc/transcription_p53_nips2008.ipynb
```

Contents:

1. Install/ensure `pods` + `GPyc` (transcription surface).
2. Load `pods.datasets.barenco_p53(pool_replicates=True)`.
3. Build `gpc.models.TranscriptionRegulation` with Michaelis–Menten activation,
   exp link, pin p21 sensitivity, grid `P=121` (or smaller smoke grid).
4. Short `transcription_mcmc` (CV + RW or HMC); plot TF profile and kinetics.
5. Note paper iteration counts and MAS vs PUMA preprocessing caveat.

### Dependencies

- `pods` with `barenco_p53` published on datasets_mirror (ods CIP-0007).
- `gpc` / GPyc build that includes CIP-0063 Python bindings.

## Implementation Plan

1. Land ods CIP-0007 mirror + loader.
2. Author notebook under `GPc/`.
3. Link from `GPc/index.ipynb` / README.
4. Smoke-run locally with short MCMC.

## Implementation Status

- [x] CIP drafted
- [x] Notebook authored (`GPc/transcription_p53_nips2008.ipynb`)
- [x] Linked from GPc README + index
- [ ] Smoke-run documented (needs published pods mirror + CIP-0063 wheel)
- [ ] Closed after ods CIP-0007 mirror is on `main`

## References

- Titsias, Lawrence, Rattray (2008), NIPS 21
- Barenco et al. (2006), Genome Biology 7:R25
- GPc CIP-0063; ods CIP-0007
