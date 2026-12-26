"""Appendix case study: environmental_channel."""
from .compute import compute_environmental_channel_analysis
from .figures import render_comprehensive_figure
from .types import EnvironmentalChannelAnalysis

# Re-export helpers for backward compatibility
from .core import (
    atmospheric_transmission_detailed,
    molecular_absorption_cross_section,
    rayleigh_scattering_coefficient,
    atmospheric_transmission_comprehensive,
    channel_capacity_analysis,
    optimize_wavelength_for_range,
    environmental_sensitivity_analysis,
    channel_capacity_vs_env,
)

__all__ = [
    "compute_environmental_channel_analysis",
    "render_comprehensive_figure",
    "EnvironmentalChannelAnalysis",
    "atmospheric_transmission_detailed",
    "molecular_absorption_cross_section",
    "rayleigh_scattering_coefficient",
    "atmospheric_transmission_comprehensive",
    "channel_capacity_analysis",
    "optimize_wavelength_for_range",
    "environmental_sensitivity_analysis",
    "channel_capacity_vs_env",
]
