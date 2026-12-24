SheffieldML Notebook Repository
========

This repository contains a collection of Jupyter notebooks that can be used for demonstrating our software.

We have split the notebooks into groups.

[Background](http://nbviewer.ipython.org/github/SheffieldML/notebook/blob/master/background/index.ipynb) Some background maths for understanding Gaussian processes will appear here.

[Computational Biology Notebooks](http://nbviewer.ipython.org/github/SheffieldML/notebook/blob/master/compbio/index.ipynb) Give some examples of work completed in different projects and implemented in GPy. 

[GPy Tutorial Notebooks](http://nbviewer.ipython.org/github/SheffieldML/notebook/blob/master/GPy/index.ipynb) These notebooks give short tutorials on various features of GPy. [![GPy tutorials](https://github.com/SheffieldML/notebook/actions/workflows/gpy-tutorials.yml/badge.svg)](https://github.com/SheffieldML/notebook/actions/workflows/gpy-tutorials.yml) Each of these tutorials has an Open in Colab badge. Their executed outputs are stripped on commit (`pre-commit install` after [pre-commit](https://pre-commit.com/) is available).

[GPc Tutorial Notebooks](./GPc/index.ipynb) Parallel ports for the [`gpc`](https://github.com/SheffieldML/GPc) Python façade ([CIP-0007](./cip/cip0007.md)). [![GPc tutorials](https://github.com/SheffieldML/notebook/actions/workflows/gpc-tutorials.yml/badge.svg)](https://github.com/SheffieldML/notebook/actions/workflows/gpc-tutorials.yml) Same checklist as the GPy tutorials; native C++ demos remain in the GPc repo.

[Lab Classes](http://nbviewer.ipython.org/github/SheffieldML/notebook/blob/master/lab_classes/index.ipynb) Gives a summary of notebooks that have been used in lab classes for teaching using our software. They include notebooks for undergraduate, postgraduate and summer school courses on Gaussian processes and machine learning.

See also the [notebooks associated with our open data science software repository](http://nbviewer.ipython.org/github/sods/ods/blob/master/notebooks/pods/index.ipynb).

Contributing a notebook
-----------------------

These are the conventions every notebook in the repository follows. Some are checked by CI; the rest are conventions that reviewers check. Each item says which.

**Open in Colab badge** (convention). The first markdown cell carries a badge pointing at the notebook on `main`:

```markdown
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SheffieldML/notebook/blob/main/<dir>/<name>.ipynb)
```

**Install if missing** (convention). Notebooks install their dependencies with the cells that lamd's `\installcode{library}` macro generates for talks, so a notebook runs in an empty Colab runtime and is a no-op where the library is already present. Before the first import, add a cell `import importlib.util`, then a cell holding the `install_command` helper copied verbatim from [`lamd/macros/talk-macros-code.gpp`](https://github.com/lawrennd/lamd/blob/main/lamd/macros/talk-macros-code.gpp), then a pair of cells per package:

```python
cmd = install_command('GPyc')
```

```python
%system {cmd}
```

`install_command` takes the catalog or distribution name (`GPyc`, `GPy`, `PyDeepGP`, `pods`, `scikit-learn`), looks up its pip requirement, top-level import module and version floor in lamd's [shared package catalog](https://github.com/lawrennd/lamd/blob/main/lamd/installs/packages.yml) (and `importlib.metadata`), and installs with `uv` when it is available and `pip` otherwise. Change defaults and floors in the catalog, not in notebooks. Pass a requirement as the second argument only when a notebook needs something the catalog does not give, for example `install_command('GPy', 'GPy[plotting] @ git+https://github.com/SheffieldML/GPy.git@main')` for features that are not yet on PyPI. A package that is already installed is left alone unless it is below a `>=` floor, so a notebook that needs an unreleased feature should check for it after importing and say what to install. Add a pair for every extra the notebook imports (`pods`, `matplotlib`, `scipy`, …), but not for `numpy`. Do not auto-install `climin`; notebooks that need it say so.

**Plotting** (convention). Import `matplotlib.pyplot as plt`. Do not use `%pylab`, `from pylab import *` or `import pylab`, and do not add `%matplotlib inline` in their place.

**Outputs stripped** (pre-commit hook, local only). Notebooks under `GPy/` and `GPc/` are committed without outputs. Run `pre-commit install` once and the `nbstripout` hook strips them on commit. CI does not check this, so commits made without the hook can still carry outputs.

**Executes in CI** (enforced). Every notebook under `GPy/` and `GPc/` is executed on push by the [GPy tutorials](https://github.com/SheffieldML/notebook/actions/workflows/gpy-tutorials.yml) and [GPc tutorials](https://github.com/SheffieldML/notebook/actions/workflows/gpc-tutorials.yml) workflows, through `scripts/run_gpy_tutorials.py` and `scripts/run_gpc_tutorials.py`. A notebook that cannot run in CI goes on the explicit skip list in that script, with the reason, rather than failing silently. Notebooks in `compbio/`, `background/` and `lab_classes/` are not executed by CI.

**Listed in its index** (convention). Add the notebook, with its badge, to the `index.ipynb` of its directory. A GPc port of a GPy tutorial is also paired in [`GPc/COMPARISON.md`](./GPc/COMPARISON.md), and can be reviewed side by side with `scripts/compare_gpc_gpy_notebooks.py`.

The design history behind these conventions is in [`cip/`](./cip/) (CIP-0005, 0006 and 000A for the conventions; CIP-000E for where documentation lives).