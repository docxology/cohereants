# Render and validate the CohereAnts manuscript

The eighteen numbered files in [`docs/manuscript/`](manuscript/) are the maintained sources. The
same directory owns the publication metadata, bibliography, and LaTeX preamble.
`output/manuscript/` contains a historical resolved snapshot. Rebuild in a
separate clean checkout to preserve the original tracked deposit. Its physical
directory must be named `cohereants` so Stage 04 can locate the combined PDF.

## Prepare the resolved sources

Use the tracked finite model arrays in `output/data/` and corresponding figures
in `output/figures/` from the same revision. The default hydration requires the
response-time and detection-limit arrays. It resolves manuscript quantities using
the existing numerical values and fixture configuration. The tracked arrays supply
the response-time improvement factors. The operating SNR and beamwidth use the
configured model defaults in [the variable generator](../src/manuscript_variables.py).
Hydration reuses these inputs without rerunning case studies. Use draft mode for
editing previews with missing inputs.

Set `cohereants_checkout` and `template_checkout` to absolute paths. Check out
[Template revision `87704feae0a4490ef7dad9c931d268e8c30273c2`](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2).
Use Pandoc 3.14 with pandoc-crossref built for Pandoc 3.14, XeLaTeX, and BibTeX.
See the [Template prerequisites](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/RUN_GUIDE.md).
Use the CohereAnts lock for project tests and hydration. The project declares Python 3.11 or later.
The locked install and manuscript checks were verified on CPython 3.14 and 3.15 on Linux x86-64.
The example uses Python 3.15 for hydration. Use a separate Python 3.14 environment for the pinned Template renderer.

```bash
cd "$cohereants_checkout"
uv sync --locked --python 3.15 --extra dev
TEMPLATE_ROOT="$template_checkout" MPLBACKEND=Agg \
  uv run --no-sync --python 3.15 python scripts/z_generate_manuscript_variables.py
```

## Build and check both formats

From the Template checkout, register the disposable project in an unused working slot.
Stage 03 renders the combined PDF before the combined HTML. The pinned converter
drops labels from this manuscript's LaTeX figures, and the HTML registry check
reports `Rendered figure label/path mismatch`. The reference and validation commands
require a completed Stage 03. Follow [CohereAnts issue #13](https://github.com/docxology/cohereants/issues/13).
The release HTML is available in the [tracked web snapshot](../output/web/).

```bash
cd "$template_checkout"
uv sync --locked --python 3.14 --no-dev
mkdir -p projects/working
ln -s "$cohereants_checkout" projects/working/cohereants
uv run --no-sync --python 3.14 python scripts/pipeline/stage_03_render.py --project working/cohereants --skip-manuscript-hydration &&
  uv run --no-sync --python 3.14 python "$cohereants_checkout/scripts/link_web_references.py" "$cohereants_checkout/output" &&
  uv run --no-sync --python 3.14 python scripts/pipeline/stage_04_validate.py --project working/cohereants
```

The reference step reads the combined PDF's numbered equation and figure
records and the matching generated HTML. It links equations and figures in the
combined and chapter readers. In aligned math, the link selects the
corresponding number below the shared display. It leaves formulas and the PDF
untouched. Rerun it on the same Stage 03 output after an interruption.

Open `output/pdf/cohereants_combined.pdf`, `output/web/index.html`, and
`output/reports/validation_report.json` in the CohereAnts checkout. The format
checks cover the render and the available numerical, citation, and figure
bindings. The manuscript discusses the scope of the empirical literature and
the unresolved biological hypothesis.
