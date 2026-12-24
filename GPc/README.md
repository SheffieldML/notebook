# GPc tutorial notebooks

Jupyter ports of the [GPy tutorial checklist](../GPy/index.ipynb) for the
[`gpc`](https://github.com/SheffieldML/GPc) Python façade.

| Role | Where |
|------|--------|
| Spec / checklist | [`GPy/`](../GPy/) in this repo |
| This tree | Public Jupyter / Colab share surface |
| Native C++ demos | [GPc `docs/tutorials`](https://github.com/SheffieldML/GPc/blob/main/docs/tutorials/README.md) |
| Package-local smoke notebooks | [GPc `python/examples`](https://github.com/SheffieldML/GPc/tree/main/python/examples) |

Design: [CIP-0007](../cip/cip0007.md).

## CI

[![GPc tutorials](https://github.com/SheffieldML/notebook/actions/workflows/gpc-tutorials.yml/badge.svg)](https://github.com/SheffieldML/notebook/actions/workflows/gpc-tutorials.yml)

```bash
# local smoke (needs gpc + nbclient + matplotlib)
bash scripts/run_gpc_tutorials.sh --output-dir executed-gpc-local
```

## Install

Notebooks run `install_command('GPyc')` (see "Install if missing" in the
[root README](../README.md)), which installs the **`GPyc`** distribution from
PyPI if `GPyc` / `gpc` is missing or below the floor in lamd's package catalog
(`GPyc>=0.1.1`; the import name remains `gpc`). CI pins `GPyc==0.1.1` from PyPI.

```bash
pip install -U GPyc
# optional extras:
#   pip install 'GPyc[plot]'
#   pip install 'GPyc[examples]'
export OPENBLAS_NUM_THREADS=1
```

For a local editable build of GPc:

```bash
# from a GPc checkout with make.inc configured
cd python && make
pip install -e ".[plot,examples]"
export OPENBLAS_NUM_THREADS=1
```

Set `OPENBLAS_NUM_THREADS=1` in Colab / CI as well.

## Subset status

See [index.ipynb](./index.ipynb).

GPy ↔ GPc review notes: [COMPARISON.md](./COMPARISON.md) (rubric + Wave findings; `scripts/compare_gpc_gpy_notebooks.py`).

Executable tutorials (CIP-0007 + CIP-0009): `basic_gp`, `basic_kernels`, `sparse_gp_regression`, `basic_classification` (incl. sparse), `poisson_regression`, `coregionalization_toy`, `gplvm_oil100`, `bgplvm_oil100`, `bgplvm_svi`, `mrd_toy`, `deepgp_sinc`, `damianou2013_toy_hierarchy`, `olympic_marathon`, `mlp_olympic`, `expquad_regression`, `weightspace_ridge_1d`, `sampling_hmc`, `heteroscedastic_regression`, `integral_kernel`, `svi`. Olympics / oil notebooks need `pods` (installed in CI).

NIPS 2008 p53 transcriptional regulation (CIP-000C): [`transcription_p53_nips2008`](./transcription_p53_nips2008.ipynb) — `pods.datasets.barenco_p53` (ods CIP-0007) and CIP-0063 `TranscriptionRegulation`. **Not in GPyc 0.1.0** on PyPI yet; CI skips until that attribute exists.

Also skipped on the 0.1.1 pin until the façade ships them: `inla_vs_hmc_poisson` (`INLAHyperparameters`, not in GPyc 0.1.1), `damianou2013_toy_hierarchy` (`DeepGPLVM` / GPc CIP-0065; downloads `hgplvmSampleDataTr1.mat` from SheffieldML/deepGP, not in `pods`).

