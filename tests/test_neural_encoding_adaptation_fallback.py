"""Regression tests for the neural-encoding adaptation fallback path."""

from __future__ import annotations

import numpy as np
import pytest

from src.case_studies.neural_encoding import adaptation_dynamics_analysis
from src.case_studies.neural_encoding import population as neural_population


class _FailingArgminNumpy:
    """NumPy proxy that raises ValueError for argmin to exercise the fallback."""

    def __init__(self, real_np: object) -> None:
        self._np = real_np

    def __getattr__(self, name: str) -> object:
        return getattr(self._np, name)

    def argmin(self, *args: object, **kwargs: object) -> object:
        raise ValueError("simulated degenerate adaptation window")


def test_adaptation_fallback_uses_default_time_constant(monkeypatch: pytest.MonkeyPatch) -> None:
    n_time = 101
    time_axis = np.linspace(0.0, 1.0, n_time)
    stimuli = np.zeros((1, n_time))
    stimuli[0, 10:] = 1.0
    rate_profiles = np.full((1, n_time), 10.0)
    rate_profiles[0, 10:30] = np.linspace(100.0, 20.0, 20)
    rate_profiles[0, 30:60] = 10.0
    spike_data = {
        "rate_profiles": rate_profiles,
        "time_axis": time_axis,
        "stimuli": stimuli,
    }

    monkeypatch.setattr(neural_population, "np", _FailingArgminNumpy(np))

    result = adaptation_dynamics_analysis(spike_data, stimulus_duration=0.5)

    assert result["mean_time_constant_s"] == pytest.approx(0.1)
    assert result["per_trial_metrics"][0]["time_constant_s"] == pytest.approx(0.1)
