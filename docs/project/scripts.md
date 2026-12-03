# Scripts — CohereAnts thin orchestrators

Business logic lives in `src/`. Each script here is orchestration only: path bootstrap, a
delegated call into a `src/` entrypoint, and writing figure/data artifacts under `output/`.
Contract details: [AGENTS.md](../../scripts/AGENTS.md).

## Inventory

| Script | Purpose | Delegates to |
| --- | --- | --- |
| `generate_research_figures.py` | Core manuscript figures + registry refresh | `src.figures.generate_core_manuscript_figures` |
| `generate_integrated_analysis.py` | Integrated-analysis panels + `integrated_analysis.npz` | `src.integrated_figures.generate_integrated_analysis_figures` |
| `z_generate_manuscript_variables.py` | Registry-backed `{{TOKEN}}` variables → `output/data/manuscript_variables.json` | `src/manuscript_variables.py` + template-root `infrastructure.rendering.manuscript_injection` |
| `run_all_case_studies.py` | Runs all seven appendix generators (parallel pool) | subprocess over the appendix scripts below |
| `generate_sensilla_array_directionality.py` | Appendix A — sensilla beam patterns | `src.case_studies.sensilla_array_directionality` |
| `generate_environmental_channel_analysis.py` | Appendix B — atmospheric channel | `src.case_studies.environmental_channel` |
| `generate_detection_limits.py` | Appendix C — detection limits | `src.case_studies.detection_limits` (+ `src.visualization.set_plot_style`) |
| `generate_neural_encoding_analysis.py` | Appendix D — neural encoding | `src.case_studies.neural_encoding` |
| `generate_spectral_unmixing.py` | Appendix E — spectral unmixing | `src.case_studies.spectral_unmixing` |
| `generate_plasmonic_geometry_sweep.py` | Appendix F — plasmonic geometry | `src.case_studies.plasmonic_geometry` |
| `generate_active_inference_demo.py` | Appendix G — active-inference demo | `src.case_studies.olfactory_active_inference_step` |
| `link_web_references.py` | Links equation and figure references in the combined and chapter readers using the fresh combined PDF records | `src/web_crossrefs.py` |
| `_utils.py` | Shared paths, backend, figure bundles, and NPZ dictionaries | lazy-imports `src.figure_artifacts`, `src.viz.figure_helpers` |

Appendix pattern: `compute_*()` → `render_comprehensive_figure()` →
`format_appendix_caption(label, metrics)` → `write_figure_bundle_from_script()`. Typed
analysis objects expose `.as_dict()` for NPZ sidecars via `scripts/_utils.analysis_as_dict`.

## Outputs

- `output/figures/` — `*.png` + `.caption.txt` + `.alt.txt` sidecars, indexed by `figure_registry.json`.
- `output/data/` — `*.npz` payloads, `manuscript_variables.json`.

## Tests

```bash
# From a disposable project checkout:
MPLBACKEND=Agg uv run --no-sync --python 3.13 python -m pytest tests/ --cov=src --cov-report=term-missing
```

`tests/test_figure_outputs.py` runs the figure generators via subprocess and checks
the PNG, caption, and alt-text files they write under `output/`.

## Template integration (external)

Use the [pinned Template stages](../rendering_pipeline.md) for hydration, the PDF
and HTML build, and the reference linking step.

From the project directory, use `MPLBACKEND=Agg uv run --no-sync --python 3.13 python scripts/...`
for headless model and figure commands after the [locked setup](../quickstart.md).
