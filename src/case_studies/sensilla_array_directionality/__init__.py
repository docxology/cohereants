"""Appendix case study: sensilla_array_directionality."""
from .compute import compute_sensilla_array_analysis
from .figures import render_comprehensive_figure
from .types import SensillaArrayDirectionalityAnalysis

# Re-export helpers for backward compatibility
from .core import (
    compute_beam_pattern,
    array_gain,
    design_log_periodic_array,
    design_circular_array,
    sensilla_element_pattern,
    mutual_coupling_matrix,
    array_pattern_2d,
)
from .morphology import (
    analyze_sensilla_morphology,
    frequency_response_analysis,
)

__all__ = [
    "compute_sensilla_array_analysis",
    "render_comprehensive_figure",
    "SensillaArrayDirectionalityAnalysis",
    "compute_beam_pattern",
    "array_gain",
    "design_log_periodic_array",
    "design_circular_array",
    "sensilla_element_pattern",
    "mutual_coupling_matrix",
    "array_pattern_2d",
    "analyze_sensilla_morphology",
    "frequency_response_analysis",
]
