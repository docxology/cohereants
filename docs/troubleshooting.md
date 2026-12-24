# Troubleshooting local verification

- **Dependency build fails.** Use the repository's default Python 3.13 policy in the
  [quick start](quickstart.md) for the native test suite. The
  [render guide](rendering_pipeline.md) uses a separate Python 3.14 environment for the
  pinned Template renderer.
- **Hydration cannot import `infrastructure`.** Set `TEMPLATE_ROOT` to the pinned
  Template checkout before running the project script.
- **An input array is missing.** Restore the corresponding tracked artifact from
  the same revision. Strict hydration requires the files in the [render guide](rendering_pipeline.md).
- **A token remains literal.** Check the source key against
  [the syntax guide](syntax_guide.md). Hydrate again before rendering.
- **A figure is missing.** Check `output/figures/figure_registry.json` and the
  exact cited filename in the disposable checkout.
- **Validation reports a missing or unsupported value.** In the disposable
  checkout, inspect Stage 04's `output/reports/validation_report.json` and
  compare the cited value with the [claim ledger](../data/claim_ledger.yaml).
  If Stage 03 stopped during XeLaTeX compilation, start with
  `output/pdf/_combined_manuscript.log` when it exists. An early failure may
  leave only the Stage 03 command's diagnostic output.
