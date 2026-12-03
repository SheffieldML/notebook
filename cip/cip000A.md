---
author: "Neil Lawrence"
created: "2026-12-03"
id: "000A"
last_updated: "2026-12-03"
status: "Implemented"
compressed: false
related_requirements: []
related_cips:
- "0003"
- "0004"
- "0005"
- "0006"
tags:
- cip
- colab
- gpy
- notebooks
- compbio
title: "Colab badges and install-if-missing for the full compbio/ tree"
---

# CIP-000A: Colab badges and install-if-missing for the full `compbio/` tree

> **Note**: CIPs describe HOW to achieve requirements (WHAT).
> Use `related_requirements` to link to the requirements this CIP implements.

## Status

- [x] Proposed - Initial idea documented
- [x] Accepted - Approved, ready to start work
- [x] In Progress - Actively being implemented
- [x] Implemented - Work complete, awaiting verification
- [ ] Closed - Verified and complete
- [ ] Rejected - Will not be implemented
- [ ] Deferred - Postponed

## Summary

Extend the CIP-0004 / CIP-0006 Colab house style to every notebook under
`compbio/`: an Open-in-Colab badge and a conditional GPy (plus needed extras)
bootstrap cell. Cover the **full tree**, with explicit per-notebook readiness
tiers so blocked notebooks get badges / honest defer notes rather than silent
omissions.

CIP-0004 and CIP-0006 scoped only `GPy/*.ipynb` and listed `compbio/` as a
non-goal. This CIP owns that deferred surface.

## Motivation

`compbio/` is a public teaching and paper-supplement surface (BioPreDyn,
Iterative, RADIANT, periodic-kernel supplements). Readers landing from GitHub
or papers hit empty Colab runtimes: no GPy, often no `pods`, and no badge that
opens the notebook at all.

The GPy tutorial tree already solves this. Computational-biology notebooks
deserve the same entry path, with honest call-outs where data URLs, absolute
paths, R magic, or Python-2 leftovers still block a full Colab run.

## Detailed Description

### Scope

All of `compbio/**/*.ipynb` (13 files as of 2026-12-03):

| Path | Role |
|------|------|
| `compbio/index.ipynb` | TOC |
| `compbio/Hierarchical.ipynb` | Hierarchical GP / Kalinka |
| `compbio/SingleCellDataWithGPy.ipynb` | Mouse blastocyst GP-LVM |
| `compbio/SingleCellDataWithGPyTutorial.ipynb` | Tutorial extension of above |
| `compbio/TomancakDataWithGPy.ipynb` | Drosophila Tomancak / pods |
| `compbio/SpatioTemporalGeneProteinDrosophila.ipynb` | `ODE_st` LFM |
| `compbio/transcriptionFactorActivities.ipynb` | Yeast TF activities |
| `compbio/factorAnalysis.ipynb` | Spike-and-slab GP-LVM |
| `compbio/tSNE-over-interpretation.ipynb` | t-SNE vs (B)GPLVM |
| `compbio/TFA_with_Coregion-1.ipynb` | Legacy nbformat-3 TFA draft |
| `compbio/periodic/figure1.ipynb` | Periodic-kernel supplement |
| `compbio/periodic/figure2.ipynb` | Periodic-kernel supplement |
| `compbio/periodic/figure3.ipynb` | Periodic-kernel supplement |

Sibling data `compbio/iterate.dat` is unused by the notebooks surveyed; leave
it alone unless a notebook is found to need it.

### House style (align with CIP-0004 / CIP-0006)

**Colab badge.** First markdown cell (or prepended to the title markdown):

```markdown
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SheffieldML/notebook/blob/main/compbio/<path>.ipynb)
```

Use the HTML `<a>…</a>` form only where an existing notebook already prefers
it; prefer the markdown image form used by `GPy/basic_gp.ipynb`. Branch is
always `main`. Paths include subdirs (`compbio/periodic/figure1.ipynb`).

`compbio/index.ipynb` gets a badge on itself **and** a badge beside each
listed notebook link (same pattern as `GPy/index.ipynb`).

**GPy bootstrap.** First code cell in every executable notebook that imports
GPy (identical text unless noted for extras):

```python
try:
    import GPy
except ImportError:
    import subprocess
    import sys
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "-q", "gpy[plotting]>=1.15.0"]
    )
    import GPy
```

Rationale matches CIP-0006: check-then-install; `subprocess` + `sys.executable`
(not `%pip`); PyPI floor `gpy[plotting]>=1.15.0` (not an unconditional upgrade
of an existing importable GPy). Do **not** pin `GPy @ git+…@main` here unless
a specific notebook proves it needs unreleased main-only APIs. Surveyed
kernels (`Hierarchical`, `ODE_st`, `PeriodicMatern*`, `SSGPLVM`,
`BayesianGPLVM`) remain in the current library tree.

**Extras** (same try/install pattern, only where that notebook imports them):

| Extra | Notebooks | Notes |
|-------|-----------|-------|
| `pods` | `SingleCellDataWithGPy`, `SingleCellDataWithGPyTutorial`, `TomancakDataWithGPy` | Prefer pods loaders over local CSV / R preprocessing |
| `seaborn` | `tSNE-over-interpretation` | Already imported |
| `scikit-learn` | Single-cell pair, `tSNE-over-interpretation` | Usually present on Colab; still guard if imported |
| `pandas` | Several | Usually present on Colab; guard only if a notebook fails without it |

**Do not auto-install:**

- `climin` (same CIP-0006 constraint).
- The legacy `tsne` PyPI package in `tSNE-over-interpretation`. Prefer
  `sklearn.manifold.TSNE` (or document a manual install) in the same change
  that adds the badge, so Colab does not depend on an unmaintained binding.

**Skip bootstrap** on markdown-only / index notebooks: `index.ipynb` gets
badges only.

### Readiness tiers (full-tree coverage)

Implementation covers every file. Behaviour differs by tier.

#### Tier A — badge + bootstrap (expect Colab runnable after light fixes)

| Notebook | Bootstrap extras | Light fixes in this CIP |
|----------|------------------|-------------------------|
| `periodic/figure1.ipynb` | GPy | None beyond badge/bootstrap; note GPy 0.8.8 text is historical |
| `periodic/figure2.ipynb` | GPy | Same |
| `periodic/figure3.ipynb` | GPy | Same; optional pylab → pyplot if touched (CIP-0005 spirit) |
| `factorAnalysis.ipynb` | GPy | Fix Python-2 `print` statements; synthetic data only |
| `SingleCellDataWithGPy.ipynb` | GPy + `pods` (+ sklearn if needed) | Confirm `pods.datasets.singlecell()` works headless |
| `SingleCellDataWithGPyTutorial.ipynb` | Same | Same |
| `TomancakDataWithGPy.ipynb` | GPy + `pods` | Keep `process_data_in_R = False` as default; document that the `%%R` / Bioconductor branch is **not** Colab-supported |

#### Tier B — badge + bootstrap + data-path honesty

| Notebook | Issue | This CIP’s bar |
|----------|-------|----------------|
| `SpatioTemporalGeneProteinDrosophila.ipynb` | `GPy.util.datasets.drosophila_knirps()`; Py2 `print`; `pylab` | Badge + bootstrap; Py2 `print` fix; leave dataset on GPy util (interactive/confirm download must not hang Colab — use pods-style non-interactive if available, else a short markdown warning) |
| `transcriptionFactorActivities.ipynb` | `spellman_yeast_cdc15` / `lee_yeast_ChIP` via `GPy.util.datasets`; interactive “proceed with download?” prompts; Py2 `print` | Badge + bootstrap; Py2 fix; make dataset download non-interactive for Colab/nbclient (env var or pods/GPy util flag already used elsewhere) |
| `tSNE-over-interpretation.ipynb` | `import tsne` + seaborn | Badge + GPy/seaborn bootstrap; replace `tsne` with sklearn TSNE **or** markdown “optional extra” with explicit `%pip` note |

#### Tier C — badge now; runnable Colab deferred with an in-notebook note

| Notebook | Blocker | This CIP delivers | Follow-up (out of runnable scope unless unblocked) |
|----------|---------|-------------------|-----------------------------------------------------|
| `Hierarchical.ipynb` | `staffwww.dcs.sheffield.ac.uk` Kalinka CSV URLs return **HTTP 403** (checked 2026-12-03) | Badge + GPy bootstrap + markdown warning that data URLs are broken; Py2 `print` fix if cheap | Mirror CSVs (pods or repo `datasets/`) and point the notebook at the mirror |
| `TFA_with_Coregion-1.ipynb` | nbformat **3**; absolute path `/users/suraalrashid/expression.npy`; not listed on `index.ipynb` | Convert to nbformat 4 **or** leave as-is with badge + top markdown “not Colab-runnable / local paths”; prefer **exclude from index badges** until converted | nbformat upgrade, replace absolute paths with pods/`GPy.util.datasets` or checked-in sample arrays |

#### Tier D — index only

| Notebook | This CIP |
|----------|----------|
| `index.ipynb` | Self badge + per-link badges for Tier A/B/C notebooks that remain in the public list; do not advertise `TFA_with_Coregion-1` until Tier C follow-up lands |

### Explicit non-goals

- Adding `compbio/` to the CIP-0003 GPy tutorial CI execute matrix (separate
  CIP if desired; several notebooks are long / data-heavy).
- Full CIP-0005 pylab purge across every compbio notebook (fix pylab only
  when editing a notebook for other reasons, or as a follow-up task).
- Hosting new large CEL / Affymetrix raw files in this repo.
- Porting these notebooks to GPc (CIP-0007 / 0009 territory).

### Assessment snapshot (2026-12-03)

- **0 / 13** notebooks have Colab badges or install-if-missing cells today.
- APIs still present in SheffieldML/GPy: `GPy.kern.Hierarchical`, `ODE_st`,
  `PeriodicMatern32/52`, `SSGPLVM`, dataset helpers named above.
- Highest Colab blockers: Kalinka URL 403 (`Hierarchical`), nbformat-3 +
  absolute paths (`TFA_with_Coregion-1`), interactive dataset prompts,
  legacy `tsne` import, Python-2 `print` in several files.

## Implementation Plan

1. **Accept this CIP** and open branch `cip000A-compbio-colab`.
2. **Tier A**: insert badges + bootstrap (+ pods extras); fix Py2 `print` in
   `factorAnalysis`; verify Tomancak default path stays pods-only.
3. **Tier B**: same mechanical edits; replace or document `tsne`; make yeast /
   drosophila dataset loads non-interactive where the util allows.
4. **Tier C**: badges + bootstrap + prominent “not fully Colab-runnable”
   markdown; optional Kalinka mirror as a linked backlog task rather than
   blocking the CIP.
5. **Tier D**: refresh `compbio/index.ipynb` badges.
6. **Smoke**: manually open one Tier A notebook via the badge URL shape;
   locally execute bootstrap cells with GPy already installed (except branch
   must not run) and once in a clean venv/Colab-like env.
7. **Optional follow-ups** (backlog after Accept, not required to close):
   Kalinka data mirror; nbformat-4 + data cleanup for `TFA_with_Coregion-1`;
   CIP-0003-style execute hook for a Tier A subset.

## Backward Compatibility

- Local clones with GPy already installed: bootstrap is a no-op.
- Stored outputs may remain until a later strip pass; this CIP does not
  require extending the nbstripout pre-commit hook to `compbio/` (optional
  follow-up).
- Readers on old GPy (&lt;1.15) keep their environment; only missing GPy
  triggers install of `>=1.15.0`.
- Changing `tSNE-over-interpretation` from `tsne` to sklearn changes a
  dependency, not the scientific claim; note it in the notebook.

## Testing Strategy

- Diff review: every in-scope notebook has the badge URL path matching its
  repo path; every GPy-importing notebook has the canonical bootstrap as the
  first code cell.
- With GPy present: run first code cell of each Tier A notebook — must not
  hit the network.
- Clean environment (venv or Colab): Tier A notebooks import GPy after
  bootstrap; Single-cell / Tomancak also import `pods`.
- Tier C: confirm markdown warning is visible above the first failure point;
  do not claim “Open in Colab and Run all” for Hierarchical / TFA-Coregion.
- No requirement to add `compbio/` to CI execute in this CIP; smoke is manual
  or a one-off script under `scripts/` if useful.

## Related Requirements

No formal `requirements/` entries yet in this repo for Colab pedagogy. This
CIP continues the informal outcome established by CIP-0004 / CIP-0006:
notebooks in this repository should open and install their library floor on
Colab without prior local setup.

## Implementation Status

- [x] CIP accepted
- [x] Tier A badges + bootstrap (+ pods where needed)
- [x] Tier A Py2 / docs fixes (`factorAnalysis`, Tomancak R-branch note)
- [x] Tier B badges + bootstrap + tsne/dataset non-interactive fixes
- [x] Tier C badges + bootstrap + Colab-limitation notes
- [x] `compbio/index.ipynb` badge pass
- [x] Smoke verification (Tier A + bootstrap no-op with GPy present)
- [x] Follow-up backlog tasks filed for Kalinka mirror and TFA-Coregion cleanup

## References

- [CIP-0004](./cip0004.md) — Colab badges for `GPy/`
- [CIP-0006](./cip0006.md) — Install GPy if missing (explicitly excluded `compbio/`)
- [CIP-0005](./cip0005.md) — pylab → matplotlib
- [CIP-0003](./cip0003.md) — execute tutorials in CI (still excludes `compbio/`)
- Assessment date: 2026-12-03 (badge/install scan + staffwww HEAD 403 + GPy API presence check)
- Tree: https://github.com/SheffieldML/notebook/tree/main/compbio
