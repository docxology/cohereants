# Changelog

CohereAnts follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Development versions use calendar dates in `YYYY.MM.DD` form.

## [Unreleased]

### Fixed

- Keep single-group response summaries descriptive and compute two-sided power
  from the requested design or the pooled effect of two observed groups.
- Correct FastICA whitening, the row-wise update and reconstruction in band space.
- Return complex array currents in input wavelength order for both coupling modes.

## [2026.12.30] (planned)

### Changed

- Align the package, CLI banner and manuscript metadata on a development
  date. Preserve the publication record for v1.0.0.

## [1.0.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
