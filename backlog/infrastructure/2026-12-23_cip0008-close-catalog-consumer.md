---
id: "2026-12-23_cip0008-close-catalog-consumer"
title: "CIP-0008: verify the lamd catalog consumer and drop the pods git override"
status: "In Progress"
priority: "Low"
created: "2026-12-23"
last_updated: "2026-12-23"
category: "infrastructure"
related_cips: ["0008"]
owner: "Neil Lawrence"
dependencies: []
tags:
- backlog
- installs
- ci
---

# Task: Close out the CIP-0008 catalog consumer

> **Note**: Backlog tasks are DOING the work defined in CIPs (HOW).
> Use `related_cips` to link to CIPs. Don't link directly to requirements (bottom-up pattern).

## Description

CIP-0008's implementation checklist is complete on `main`: `installs.yml` has
the catalog/overrides/profiles shape and `scripts/install_from_yaml.py` merges
the lamd catalog. What remains is verification and retiring the temporary
`pods` override that pointed at ods git `main` for the F1 loader.

## Acceptance Criteria

- [x] `pods` override points at PyPI (`pods>=0.1.20`), which carries the
      `f1_2011_practice_qualifying` and `barenco_p53` loaders
- [ ] GPy tutorials CI (`gpy-tutorials` profile) passes with the PyPI pods
- [ ] GPy override removed once GPy 1.20 is on PyPI (CIP-001F)
- [ ] CIP-0008 moved to Implemented, then Closed

## Implementation Notes

The lamd catalog (`lamd/installs/packages.yml`) still lists
`pods: git+https://github.com/lawrennd/ods.git`. Changing the shared default is
a lamd decision; this repo pins the PyPI floor through `overrides.packages`.

## Related

- CIP: 0008
- lamd CIP-001C

## Progress Updates

### 2026-12-23

Task created. Confirmed the PyPI `pods` 0.1.20 wheel contains the F1 loader and
its test; switched the override from ods git `main` to `pods>=0.1.20`.
