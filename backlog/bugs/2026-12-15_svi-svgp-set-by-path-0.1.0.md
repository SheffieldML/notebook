---
id: "2026-12-15_svi-svgp-set-by-path-0.1.0"
title: "Update GPc/svi.ipynb for GPyc 0.1.0 SVGP→CSvgp API"
status: "Ready"
priority: "High"
created: "2026-12-15"
last_updated: "2026-12-15"
category: "bugs"
related_cips: ["0009", "000C"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- gpc
- tutorials
- svgp
- svi
---

# Task: Update GPc/svi.ipynb for GPyc 0.1.0 SVGP→CSvgp API

## Description

On `GPyc==0.1.0`, `gpc.models.SVGP` wraps uncollapsed `CSvgp` (CIP-005C Wave 2)
and no longer exposes `set_by_path`. Passing a kernel object
(`RBF(1) + White(1)`) is coerced to the string `"rbf"`. Tutorial CI fails with:

```text
AttributeError: 'SVGP' object has no attribute 'set_by_path'
```

The runner currently skips `svi.ipynb` until `gpc.models.SVGP.set_by_path`
exists (or the notebook is rewritten for the 0.1.0 API).

## Acceptance Criteria

- [ ] Notebook runs on `GPyc==0.1.0` (or the current CI pin) without skip
- [ ] White-noise / inducing setup uses the supported 0.1.0 façade (string
      kernel + documented knobs, or a restored `set_by_path` if GPc re-adds it)
- [ ] Markdown notes the SVGP rename / collapsed vs uncollapsed distinction
      (`SparseGPRegression` for DTCVAR)
- [ ] `SKIP_UNTIL_FEATURE` entry for `svi.ipynb` removed

## Implementation Notes

- Collapsed story stays in `sparse_gp_regression.ipynb`.
- Prefer teaching the string-kernel `SVGP`/`CSvgp` path rather than waiting for
  a `set_by_path` reintroduction, unless ParameterTree work already restores it.

## Related

- Notebook CIP-0009 SVI twin (Completed authoring; CI broken on 0.1.0)
- GPc CIP-005C Wave 2 SVGP rename

## Progress Updates

### 2026-12-15

Observed on notebook PR #65 under `GPyc==0.1.0`; skip wired in
`scripts/run_gpc_tutorials.py`.
