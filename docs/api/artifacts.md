# Scripts and artifact contracts

The [scripts guide](../project/scripts.md) lists the figure generators and
seven appendix entry points with their implementation modules. Run them
after the [locked setup](../quickstart.md) in a disposable checkout.

| Entry point | Inputs and effect |
| --- | --- |
| [Core figures](../../scripts/generate_research_figures.py) | Uses the local project root. Writes core figures and model arrays, then builds and checks the figure registry. |
| [Integrated figures](../../scripts/generate_integrated_analysis.py) | Uses the local project root. Delegates to the integrated figure pipeline with data and figure output directories. |
| [Case-study runner](../../scripts/run_all_case_studies.py) | Runs the seven appendix entry points and reports subprocess success or failure. |
| [Manuscript variable generator](../../scripts/z_generate_manuscript_variables.py) | Reads the project configuration and model arrays and writes `output/data/manuscript_variables.json`. Set `TEMPLATE_ROOT` for the pinned tooling. `--allow-draft` permits fallback values when analysis outputs are unavailable. |
| [Web reference linker](../../scripts/link_web_references.py) | Takes the fresh Template output directory as a positional argument. Reads the combined PDF auxiliary numbering and rendered HTML, checks required targets, then updates the HTML readers. |

Appendix generators use [the artifact helper](../../src/figure_artifacts.py)
and the [caption utilities](../../src/viz/figure_helpers.py). The
[registry builder](../../src/figure_registry_builder.py) and
[registry contract](../../src/figure_registry_contract.py) govern how figures
and their caption and alternative-text sidecars are recorded.
The [variable source](../../src/manuscript_variables.py) and
[claim ledger](../../data/claim_ledger.yaml) connect pre-render values and
manuscript evidence. Follow the [rendering guide](../rendering_pipeline.md)
for the ordering and validation of these file interfaces.

## Figure records and validation evidence

`output/figures/figure_registry.json` is a JSON object keyed by manuscript
figure label. Each record contains `label`, `filename`, `path`, `caption`,
and `metadata`. The path is relative to the project root. The
[builder](../../src/figure_registry_builder.py) reads the caption sidecar
when present and prefers the alt-text sidecar over the built-in alt text
and caption fallback.

The [registry contract](../../src/figure_registry_contract.py) supplies
`metadata.method` and `metadata.validated_by` during generation. The latter
names the intended checks. To establish the outcome for a particular build,
read the **Figure registry** result in its
`output/reports/validation_report.json` and bind the report to the
same source and output through `output/reports/rendered_provenance.json`.
Those checks cover the renderer's figure and artifact contracts. Read each
entry's `metadata.claim_boundary` when interpreting its model output.
