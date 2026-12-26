"""Appendix case study: neural_encoding."""
from .compute import compute_neural_encoding_analysis
from .figures import render_comprehensive_figure
from .types import NeuralEncodingAnalysis

# Re-export helpers for backward compatibility
from .core import (
    information_rate_time_series,
    rate_coding_metrics,
    generate_spike_trains,
    analyze_spike_train_statistics,
    temporal_coding_analysis,
)
from .population import (
    population_coding_analysis,
    mutual_information_analysis,
    odor_discrimination_analysis,
    adaptation_dynamics_analysis,
)

__all__ = [
    "compute_neural_encoding_analysis",
    "render_comprehensive_figure",
    "NeuralEncodingAnalysis",
    "information_rate_time_series",
    "rate_coding_metrics",
    "generate_spike_trains",
    "analyze_spike_train_statistics",
    "temporal_coding_analysis",
    "population_coding_analysis",
    "mutual_information_analysis",
    "odor_discrimination_analysis",
    "adaptation_dynamics_analysis",
]
