# Python imports

Use these imports from the repository environment set up by the
[quick start](../quickstart.md). The [package facade](../../src/__init__.py)
defines the `src` imports in the first table. It resolves some analysis and
plotting names on first access.

| Domain or owner | `src` facade names |
| --- | --- |
| [Physical calculations](../../src/core.py) | `calculate_wavelength_from_wavenumber`, `calculate_wavenumber_from_wavelength`, `calculate_atmospheric_transmission`, `calculate_response_time_improvement` |
| [Sensilla analysis](../../src/sensilla.py) | `analyze_sensilla_dimensions`, `generate_sensilla_visualization`, `calculate_wavelength_matching` |
| [Spectroscopy](../../src/spectroscopy.py) | `analyze_chc_spectra`, `calculate_spectral_overlap`, `generate_spectral_plots` |
| [Behavioral analysis](../../src/behavioral.py) | `analyze_behavioral_response`, `calculate_response_statistics`, `generate_behavioral_plots` |
| [Fermi estimates](../../src/fermi_estimation.py) | `FermiEstimator`, `create_sample_fermi_analysis` |
| [Material models](../../src/meta_material_framework.py) | `MetaMaterialAnalyzer`, `create_sample_metamaterial_analysis` |
| [Integrated analysis](../../src/integrated_analysis.py) | `IntegratedAnalyzer`, `create_sample_integrated_analysis`, `run_comprehensive_analysis` |
| [Configuration](../../src/config.py) | `ConfigManager`, `get_config`, `init_config`, `set_temperature`, `set_plot_style`, `enable_verbose_logging`, `set_random_seed` |
| [Visualization](../../src/viz/__init__.py) | `AdvancedVisualizer`, `PlotStyler`, `create_publication_figure`, `get_colorblind_palette`, `create_subplots` |
| [Case studies](../../src/case_studies/__init__.py) | `compute_beam_pattern`, `array_gain`, `design_log_periodic_array`, `atmospheric_transmission_detailed`, `channel_capacity_vs_env`, `min_detectable_power`, `snr_curve`, `operating_point`, `information_rate_time_series`, `rate_coding_metrics`, `nmf_unmix`, `lda_baseline`, `sweep_plasmonic_quality`, `olfactory_active_inference_step` |
| [Package information and demo](../../src/__init__.py) | `get_package_info`, `run_demo_analysis` |

The [configuration module](../../src/config.py) owns process-wide settings.
Plotting functions, integrated analysis and the demo can have output side
effects. Check the function signature for output path parameters before
calling those interfaces from a disposable checkout.

## Module-level exports

These modules declare their own `__all__`. Names recur where the package,
compatibility facades, or case-study facades re-export a definition. Follow
the linked modules for parameter types, defaults, and implementation owners.

| Module | Declared names |
| --- | --- |
| [Analysis compatibility facade](../../src/insect_analysis.py) | `calculate_wavelength_from_wavenumber`, `calculate_wavenumber_from_wavelength`, `calculate_atmospheric_transmission`, `calculate_response_time_improvement`, `analyze_sensilla_dimensions`, `generate_sensilla_visualization`, `calculate_wavelength_matching`, `analyze_chc_spectra`, `calculate_spectral_overlap`, `generate_spectral_plots`, `analyze_behavioral_response`, `calculate_response_statistics`, `generate_behavioral_plots`, `FermiEstimator`, `create_sample_fermi_analysis`, `MetaMaterialAnalyzer`, `create_sample_metamaterial_analysis`, `IntegratedAnalyzer`, `create_sample_integrated_analysis`, `run_comprehensive_analysis` |
| [Behavioral analysis and statistics](../../src/behavioral.py) | `BehavioralData`, `StatisticalAnalyzer`, `BehavioralAnalyzer`, `analyze_behavioral_response`, `calculate_power_analysis`, `calculate_response_statistics`, `generate_behavioral_plots` |
| [Visualization package](../../src/viz/__init__.py) | `AdvancedVisualizer`, `create_publication_figure`, `PlotStyler`, `set_plot_style`, `get_colorblind_palette`, `create_subplots`, `flatten_axes`, `generate_behavioral_plots`, `plot_behavioral_histogram`, `plot_behavioral_time_series`, `plot_correlation_heatmap`, `plot_receptor_specificity_curve`, `receptor_specificity_curve`, `plotly_title_text`, `plotly_trace_values` |
| [Advanced visualization](../../src/viz/advanced.py) | `HAS_SEABORN`, `AdvancedVisualizer`, `_plotly_available`, `_validate_xy_arrays`, `create_accessible_figure`, `create_publication_figure` |
| [Visualization compatibility facade](../../src/visualization.py) | `HAS_SEABORN`, `AdvancedVisualizer`, `PlotStyler`, `_plotly_available`, `create_accessible_figure`, `create_publication_figure`, `create_subplots`, `flatten_axes`, `get_colorblind_palette`, `set_plot_style` |
| [Integrated figure builders](../../src/integrated_figures.py) | `create_comprehensive_analysis_figures`, `create_information_analysis_figure`, `create_metamaterial_properties_figure`, `create_system_performance_figure`, `create_cross_domain_synthesis_figure`, `create_composite_summary_figure`, `generate_integrated_analysis_figures` |
| [Appendix facade](../../src/case_studies/__init__.py) | `compute_beam_pattern`, `array_gain`, `design_log_periodic_array`, `atmospheric_transmission_detailed`, `channel_capacity_vs_env`, `compute_detection_limits_analysis`, `render_detection_limits_figure`, `compute_environmental_channel_analysis`, `render_environmental_channel_figure`, `information_rate_time_series`, `rate_coding_metrics`, `compute_neural_encoding_analysis`, `render_neural_encoding_figure`, `nmf_unmix`, `lda_baseline`, `compute_spectral_unmixing_analysis`, `render_spectral_unmixing_figure`, `sweep_plasmonic_quality`, `compute_plasmonic_geometry_analysis`, `render_plasmonic_geometry_figure`, `compute_sensilla_array_analysis`, `render_sensilla_array_figure`, `olfactory_active_inference_step` |
| [A · Directionality](../../src/case_studies/sensilla_array_directionality/__init__.py) | `compute_sensilla_array_analysis`, `render_comprehensive_figure`, `SensillaArrayDirectionalityAnalysis` |
| [B · Atmospheric channel](../../src/case_studies/environmental_channel/__init__.py) | `compute_environmental_channel_analysis`, `render_comprehensive_figure`, `EnvironmentalChannelAnalysis` |
| [C · Detection limits](../../src/case_studies/detection_limits/__init__.py) | `compute_detection_limits_analysis`, `render_comprehensive_figure`, `DetectionLimitsAnalysis` |
| [D · Neural encoding](../../src/case_studies/neural_encoding/__init__.py) | `compute_neural_encoding_analysis`, `render_comprehensive_figure`, `NeuralEncodingAnalysis` |
| [F · Plasmonic geometry](../../src/case_studies/plasmonic_geometry/__init__.py) | `compute_plasmonic_geometry_analysis`, `render_comprehensive_figure`, `PlasmonicGeometryAnalysis` |

## Numerical results

- `src.behavioral.analyze_behavioral_response` returns the mean, sample standard
  deviation, label and count of a single observed vector. One observation has
  undefined sample deviation. A test, interval, effect size or significance
  flag requires a control group. The two-group wrapper retains its magnitude
  and offset preprocessing for compatibility.
- `src.behavioral.calculate_power_analysis` evaluates two-sided independent
  t-test power with the noncentral t distribution. For two observed groups it
  uses pooled Cohen's d and both sample sizes. In the design form, pass
  `n_subjects` per group and the standardized `effect_size`. The treatment
  vector does not determine the planned effect. The result gives the smaller
  group size in `sample_size`. The legacy `required_sample_size` field is NaN
  because no target power was specified.
- `src.case_studies.sensilla_array_directionality.array_pattern_2d` returns
  `currents_used` with shape `(n_wavelengths, n_elements)`. Row order matches
  `patterns`. Each uncoupled row contains the supplied weights.
- `src.case_studies.spectral_unmixing.independent_component_analysis_spectra`
  limits the component count to the centered numerical rank. Its unmixing
  matrix acts on whitened data. Multiply the recovered components by
  `mixing_matrix.T` and add the original band means to reconstruct the
  retained subspace. Component sign and order are arbitrary.

## Internal workflow boundaries

- [Spectral unmixing](../../src/case_studies/spectral_unmixing/__init__.py)
  exposes its analysis result, compute and figure functions, classifiers,
  and spectral helpers through direct imports. [Active inference](../../src/case_studies/active_inference.py)
  supplies the Appendix G computation.
- [Ant stack](../../src/ant_stack/) separates sensilla and spectroscopy
  (`antbody`), circuit and olfaction models (`antbrain`), and olfaction
  and stigmergy policies (`antmind`).
- [Core figure production](../../src/figures/__init__.py) writes figures
  and data and refreshes the figure registry. [Analysis and figure
  artifacts](artifacts.md) describes the file handoff.

Use the [source guide](../project/source.md) and [architecture](../architecture.md)
for modules outside the package facades.
