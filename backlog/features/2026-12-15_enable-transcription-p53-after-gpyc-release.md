---
id: "2026-12-15_enable-transcription-p53-after-gpyc-release"
title: "Enable transcription_p53_nips2008 once TranscriptionRegulation is on PyPI"
status: "Completed"
priority: "High"
created: "2026-12-15"
last_updated: "2026-12-23"
category: "features"
related_cips: ["000C"]
owner: "Neil Lawrence"
dependencies:
- "GPc: cut wheel with CIP-0063 (0.1.1 or rc)"
tags:
- backlog
- gpc
- tutorials
- transcription
- cip000C
- cip0063
---

# Task: Enable transcription_p53_nips2008 once TranscriptionRegulation is on PyPI

## Description

`GPc/transcription_p53_nips2008.ipynb` (notebook CIP-000C) needs
`gpc.models.TranscriptionRegulation` from GPc CIP-0063. That code is on
`SheffieldML/GPc` `main` (closed 2026-12-14) but **not** in PyPI `GPyc==0.1.0`
(tagged 2026-12-13, the day before close). CI therefore skips the notebook via
`SKIP_UNTIL_FEATURE` until the attribute exists on the pinned wheel.

Do **not** special-case a raw `pip install git+https://github.com/SheffieldML/GPc`
for this notebook in tutorial CI: the package is a native extension wheel;
source installs need the full C++/BLAS build matrix and will flake Colab and
Actions. Prefer a published wheel.

## Recommended path

1. **GPc cuts `GPyc==0.1.1rc1` (or `0.1.1a1`) on TestPyPI** including CIP-0063
   Python surfaces — same pattern as historical a8/a12/a13 notebook pins.
2. Optional CI job or temporary pin against TestPyPI to unskip and smoke the
   notebook before promoting.
3. **Promote `GPyc==0.1.1` to PyPI**; bump
   `.github/workflows/gpc-tutorials.yml` and remove the
   `transcription_p53_nips2008` skip.

A full release candidate on PyPI (not only TestPyPI) is fine if the team wants
Colab users on `pip install GPyc==0.1.1rc1` without TestPyPI index config.

## Acceptance Criteria

- [x] A published GPyc build (TestPyPI rc/alpha or PyPI 0.1.1+) exports
      `gpc.models.TranscriptionRegulation`
- [x] `scripts/run_gpc_tutorials.py` no longer skips
      `transcription_p53_nips2008.ipynb`
- [x] Workflow pin documents the floor (`GPyc>=0.1.1` or the rc used)
- [x] Short MCMC smoke passes under `run_gpc_tutorials.py` with
      `pods.datasets.barenco_p53`

## Implementation Notes

- Data path already live: `lawrennd/datasets_mirror` `barenco_p53/` + ods
  CIP-0007 loader (ods PR #14).
- Notebook install cell already asserts the attribute; keep that as the Colab
  guard once the wheel exists.
- Avoid GitHub-HEAD installs in the shared tutorial workflow; if an emergency
  preview is needed, use a **workflow_dispatch-only** job with an explicit
  wheel artifact URL, not `git+https` source builds.

## Related

- Notebook CIP-000C; GPc CIP-0063 / REQ-0027
- ods CIP-0007 (`pods.datasets.barenco_p53`)
- Precedent: `2026-12-03_gpc-inla-vs-hmc-a13.md` (skip until façade on wheel)

## Progress Updates

### 2026-12-15

CI on PR #65 with `GPyc==0.1.0` failed the notebook assert; skip restored.
Confirmed attribute absent from PyPI 0.1.0 / a13 / a14 wheels; present on GPc
`main` after CIP-0063 close.

### 2026-12-23

`GPyc==0.1.1` is on PyPI with `TranscriptionRegulation`. Workflow pin moved to
`GPyc==0.1.1`, and the `SKIP_UNTIL_FEATURE` entry is removed. Two more issues
surfaced when running the notebook:

- PyPI `pods` 0.1.19 predates `barenco_p53` (ods #14). ods #15 releases
  `pods` 0.1.20; the workflow now pins `pods>=0.1.20`.
- With `responses="activation"`, GPc's default priors leave the free
  sensitivities without a prior, so `transcription_mcmc` refused an improper
  posterior. The notebook now adds `gamma:1,1` sensitivity priors on the
  non-reference genes, as GPc `examples/demo_p53.cpp` does.

Local run (GPyc 0.1.1 wheel, ods main): the p53 notebook passes in ~2 s at the
short-run settings. In the full tutorial run, every other notebook passed and
`damianou2013_toy_hierarchy` now runs too (`DeepGPLVM` is in 0.1.1). Remaining:
merge after `pods` 0.1.20 is on PyPI and CI is green.

`pods` 0.1.20 is on PyPI. The GPc tutorials workflow on PR #67 installs
`GPyc==0.1.1` and `pods>=0.1.20` from PyPI and runs
`transcription_p53_nips2008.ipynb` to PASS (22 passed, 3 skipped, 0 failed).
GPc #276 now adds the sensitivity priors by default, but it postdates 0.1.1,
so the notebook keeps its explicit `gamma:1,1` priors: they are required on
the 0.1.1 pin and they show the reader where the identifiability comes from.
Completed.
