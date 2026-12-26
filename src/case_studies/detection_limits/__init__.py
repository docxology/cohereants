"""Appendix case study: detection_limits."""
from .compute import compute_detection_limits_analysis
from .figures import render_comprehensive_figure
from .types import DetectionLimitsAnalysis

# Re-export helpers for backward compatibility
from .core import (
    min_detectable_power,
    snr_curve,
    roc_analysis,
    detection_performance_vs_snr,
    sensitivity_analysis,
    operating_regions_analysis,
)
from .noise import (
    noise_floor_analysis,
    detection_range_analysis,
    optimize_detection_parameters,
    operating_point,
)

__all__ = [
    "compute_detection_limits_analysis",
    "render_comprehensive_figure",
    "DetectionLimitsAnalysis",
    "min_detectable_power",
    "snr_curve",
    "roc_analysis",
    "detection_performance_vs_snr",
    "sensitivity_analysis",
    "operating_regions_analysis",
    "noise_floor_analysis",
    "detection_range_analysis",
    "optimize_detection_parameters",
    "operating_point",
]
