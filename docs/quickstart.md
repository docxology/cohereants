# Quick start

Create a locked environment in a disposable CohereAnts checkout. The figure tests
write to `output/` in that checkout. The repository selects Python 3.13 by default,
which has wheels for the locked numerical dependencies on common platforms. The
package supports Python 3.11 and later; 3.13 is the verified development environment.
Pass the same version to `uv sync` and `uv run` so both commands request one interpreter.

```bash
uv sync --locked --python 3.13 --extra dev
MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  uv run --no-sync --python 3.13 python -m pytest tests/ --cov=src --cov-fail-under=90 -q
```

These tests use finite arrays, local model fixtures, and, when present,
local render artifacts. They do not use field specimens, equipment, or
outside data services. See [testing](project/tests.md) for optional PDF cases.

For the paper, follow [the pinned build](rendering_pipeline.md).
The [output guide](output_conventions.md) describes the deposited files and
the local results a rebuild creates.
