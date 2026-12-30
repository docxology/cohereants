# Versioning and releases

CohereAnts uses `YYYY.MM.DD` for development versions. The planned version
is `2026.12.30`. Keep `pyproject.toml`, the `cohereants` entry in `uv.lock`,
both package version constants, citation files, manuscript configuration
and changelog aligned. Cite the exact commit for unreleased work.

## Published work

The [concept DOI](https://doi.org/10.5281/zenodo.20450880) points to the
latest published edition. The [v1.0.0 DOI](https://doi.org/10.5281/zenodo.20450970)
identifies the 29 May 2026 deposit. The [December entry](../releases/v1.0.0.md)
records repository compliance work. The tracked `output/` files remain
historical artifacts.

The pre-migration [citation](../releases/v1.0.0/CITATION.cff),
[Zenodo metadata](../releases/v1.0.0/zenodo.json),
[CodeMeta](../releases/v1.0.0/codemeta.json) and
[paper configuration](../releases/v1.0.0/config.yaml) preserve the records
as they appeared on main before the switch.

Before a release, regenerate derived docs, run tests and add release notes
under `docs/releases/`. Tag only with maintainer authorization. Never move
or delete tags or minted DOIs.
