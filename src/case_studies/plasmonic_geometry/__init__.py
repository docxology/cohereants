"""Appendix case study: plasmonic_geometry."""
from .compute import compute_plasmonic_geometry_analysis
from .figures import render_comprehensive_figure
from .types import PlasmonicGeometryAnalysis

# Re-export helpers for backward compatibility
from .core import (
    drude_model_permittivity,
    mie_scattering_sphere,
    coupled_dipoles_near_field,
    optimize_plasmonic_geometry,
    sweep_plasmonic_quality,
    field_distribution_near_particle,
)

__all__ = [
    "compute_plasmonic_geometry_analysis",
    "render_comprehensive_figure",
    "PlasmonicGeometryAnalysis",
    "drude_model_permittivity",
    "mie_scattering_sphere",
    "coupled_dipoles_near_field",
    "optimize_plasmonic_geometry",
    "sweep_plasmonic_quality",
    "field_distribution_near_particle",
]
