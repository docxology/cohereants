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
[Template revision `0a2dd6844e1ddef14d208b21c2bdacb4f2940d4f`](https://github.com/docxology/template/tree/0a2dd6844e1ddef14d208b21c2bdacb4f2940d4f).
Use Pandoc 3.14 with pandoc-crossref built for Pandoc 3.14, XeLaTeX, and BibTeX.
See the [Template prerequisites](https://github.com/docxology/template/blob/0a2dd6844e1ddef14d208b21c2bdacb4f2940d4f/docs/RUN_GUIDE.md).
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
Stage 03 renders the PDF and the combined and split HTML readers. The
[qualified converter](https://github.com/docxology/template/pull/442) preserves
the authored LaTeX figure IDs. Check every figure and its alternative text
before linking the equation and figure references and running Stage 04. The
final command verifies that the rendered provenance matches the current
sources and outputs.

The [renderer qualification](https://github.com/docxology/template/issues/433)
records a 67-page PDF, 19 HTML files and 16 labeled figures with their exact
alternatives for [this manuscript revision](https://github.com/docxology/cohereants/commit/1517fc594205431b35b7fd63e1ed4bd8c1f1f84d).
The [tracked web snapshot](../output/web/) remains the archived edition.

```bash
(
  set -e
  cd "$template_checkout"
  uv sync --locked --python 3.14 --no-dev
  mkdir -p projects/working
  ln -s "$cohereants_checkout" projects/working/cohereants
  uv run --no-sync --python 3.14 python scripts/pipeline/stage_03_render.py \
    --project working/cohereants --skip-manuscript-hydration
  uv run --no-sync --python 3.14 python - "$cohereants_checkout" <<'PY'
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

from infrastructure.rendering._figure_alt_registry import FigureAltRegistry
from infrastructure.rendering._web_postprocess import replace_figure_alts
from infrastructure.rendering.manuscript_discovery import discover_manuscript_files


class FigureIDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.images = Counter()
        self.active_id = None

    def handle_starttag(self, tag, attributes):
        if tag == "figure":
            self.active_id = dict(attributes).get("id")
            self.ids[self.active_id] += 1
        elif tag == "img" and self.active_id is not None:
            self.images[self.active_id] += 1

    def handle_endtag(self, tag):
        if tag == "figure":
            self.active_id = None


project = Path(sys.argv[1])
output = project / "output"
registry_path = output / "figures/figure_registry.json"
registry = FigureAltRegistry.load_optional(registry_path)
index = (output / "web/index.html").read_text(encoding="utf-8")
if replace_figure_alts(index, registry_path=registry_path) != index:
    raise SystemExit("Combined HTML figure descriptions differ from the registry.")
latex_label = re.compile(r"\\label\s*\{\s*(fig:[^}\s]+)\s*\}")
expected = {
    label
    for source in discover_manuscript_files(project / "docs/manuscript")
    for label in latex_label.findall(source.read_text(encoding="utf-8"))
}
figures = FigureIDs()
figures.feed(index)
if not expected or any(
    registry.by_label(label) is None or figures.ids[label] != 1 or figures.images[label] != 1
    for label in expected
):
    raise SystemExit("Combined HTML must contain each authored figure ID exactly once with an image and a registry entry.")
PY
  uv run --no-sync --python 3.14 python "$cohereants_checkout/scripts/link_web_references.py" "$cohereants_checkout/output"
  uv run --no-sync --python 3.14 python scripts/pipeline/stage_04_validate.py --project working/cohereants
  uv run --no-sync --python 3.14 python - <<'PY'
from pathlib import Path

from infrastructure.validation.publication.rendered_provenance import validate_current_rendered_provenance

result = validate_current_rendered_provenance(Path.cwd(), "working/cohereants")
if not result.valid:
    raise SystemExit("\n".join(map(str, result.issues)))
PY
)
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
