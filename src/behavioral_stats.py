"""
Statistical analysis for behavioral response data.

Computation-only module; plotting lives in ``viz.behavioral_plots``.
"""

import numpy as np
from typing import Any, Dict, List
from scipy import stats


class BehavioralData:
    """Container for behavioral response data with validation."""

    def __init__(self, treatment_times: List[float], control_times: List[float]):
        """
        Initialize behavioral data.

        Args:
            treatment_times: Response times under treatment conditions
            control_times: Response times under control conditions

        Raises:
            ValueError: If inputs are invalid
        """
        if not isinstance(treatment_times, list) or not isinstance(control_times, list):
            raise ValueError("Treatment and control times must be lists")

        if not treatment_times or not control_times:
            raise ValueError("Both treatment and control times must contain data")

        for i, time in enumerate(treatment_times):
            if not isinstance(time, (int, float)) or time <= 0:
                raise ValueError(f"Treatment time at index {i} must be a positive number, got {time}")

        for i, time in enumerate(control_times):
            if not isinstance(time, (int, float)) or time <= 0:
                raise ValueError(f"Control time at index {i} must be a positive number, got {time}")

        self.treatment_times = np.array(treatment_times, dtype=float)
        self.control_times = np.array(control_times, dtype=float)

    @property
    def treatment_mean(self) -> float:
        """Mean response time under treatment conditions."""
        return float(np.mean(self.treatment_times))

    @property
    def control_mean(self) -> float:
        """Mean response time under control conditions."""
        return float(np.mean(self.control_times))

    @property
    def treatment_std(self) -> float:
        """Standard deviation of treatment response times."""
        return float(np.std(self.treatment_times, ddof=1))

    @property
    def control_std(self) -> float:
        """Standard deviation of control response times."""
        return float(np.std(self.control_times, ddof=1))

    @property
    def difference(self) -> float:
        """Difference between treatment and control means."""
        return self.treatment_mean - self.control_mean

    @property
    def can_perform_statistics(self) -> bool:
        """Check if we have enough data for statistical testing."""
        return len(self.treatment_times) >= 2 and len(self.control_times) >= 2

    @property
    def sample_sizes(self) -> Dict[str, int]:
        """Get sample sizes for both groups."""
        return {"treatment": len(self.treatment_times), "control": len(self.control_times)}


class StatisticalAnalyzer:
    """Statistical analysis for behavioral data."""

    def __init__(self, alpha: float = 0.05):
        """
        Initialize statistical analyzer.

        Args:
            alpha: Significance level for hypothesis testing
        """
        self.alpha = alpha

    def perform_t_test(self, behavioral_data: BehavioralData) -> Dict[str, float]:
        """
        Perform independent t-test comparing treatment and control groups.

        Args:
            behavioral_data: BehavioralData object to analyze

        Returns:
            Dictionary containing t-test results
        """
        if not behavioral_data.can_perform_statistics:
            return {"t_statistic": np.nan, "p_value": np.nan, "degrees_of_freedom": np.nan}

        try:
            t_stat, p_value = stats.ttest_ind(
                behavioral_data.treatment_times,
                behavioral_data.control_times,
                equal_var=False,
            )

            n1, n2 = len(behavioral_data.treatment_times), len(behavioral_data.control_times)
            s1, s2 = behavioral_data.treatment_std, behavioral_data.control_std

            df = ((s1**2 / n1 + s2**2 / n2) ** 2) / ((s1**2 / n1) ** 2 / (n1 - 1) + (s2**2 / n2) ** 2 / (n2 - 1))

            return {"t_statistic": float(t_stat), "p_value": float(p_value), "degrees_of_freedom": float(df)}

        except Exception:
            return {"t_statistic": np.nan, "p_value": np.nan, "degrees_of_freedom": np.nan}

    def calculate_cohens_d(self, behavioral_data: BehavioralData) -> float:
        """
        Calculate Cohen's d effect size.

        Args:
            behavioral_data: BehavioralData object to analyze

        Returns:
            Cohen's d effect size
        """
        if not behavioral_data.can_perform_statistics:
            return np.nan

        try:
            n1, n2 = len(behavioral_data.treatment_times), len(behavioral_data.control_times)
            s1, s2 = behavioral_data.treatment_std, behavioral_data.control_std

            pooled_std = np.sqrt(((n1 - 1) * s1**2 + (n2 - 1) * s2**2) / (n1 + n2 - 2))

            if pooled_std == 0:
                return np.nan

            cohens_d = behavioral_data.difference / pooled_std
            return float(cohens_d)

        except Exception:
            return np.nan

    def calculate_confidence_interval(
        self, behavioral_data: BehavioralData, confidence: float = 0.95
    ) -> Dict[str, float]:
        """
        Calculate confidence interval for the mean difference.

        Args:
            behavioral_data: BehavioralData object to analyze
            confidence: Confidence level (default: 0.95)

        Returns:
            Dictionary containing confidence interval bounds
        """
        if not behavioral_data.can_perform_statistics:
            return {"lower_bound": np.nan, "upper_bound": np.nan, "confidence_level": confidence}

        try:
            t_result = self.perform_t_test(behavioral_data)

            if np.isnan(t_result["t_statistic"]):
                return {"lower_bound": np.nan, "upper_bound": np.nan, "confidence_level": confidence}

            n1, n2 = len(behavioral_data.treatment_times), len(behavioral_data.control_times)
            s1, s2 = behavioral_data.treatment_std, behavioral_data.control_std

            se_diff = np.sqrt(s1**2 / n1 + s2**2 / n2)

            df = t_result["degrees_of_freedom"]
            t_critical = stats.t.ppf((1 + confidence) / 2, df)

            margin_of_error = t_critical * se_diff
            lower_bound = behavioral_data.difference - margin_of_error
            upper_bound = behavioral_data.difference + margin_of_error

            return {
                "lower_bound": float(lower_bound),
                "upper_bound": float(upper_bound),
                "confidence_level": confidence,
            }

        except Exception:
            return {"lower_bound": np.nan, "upper_bound": np.nan, "confidence_level": confidence}


class BehavioralAnalyzer:
    """Main analyzer for behavioral response data."""

    def __init__(self, alpha: float = 0.05):
        """
        Initialize behavioral analyzer.

        Args:
            alpha: Significance level for hypothesis testing
        """
        self.statistical_analyzer = StatisticalAnalyzer(alpha)
        self.alpha = alpha

    def analyze_response(self, treatment_times: List[float], control_times: List[float]) -> Dict:
        """
        Perform comprehensive behavioral response analysis.

        Args:
            treatment_times: Response times under treatment conditions
            control_times: Response times under control conditions

        Returns:
            Dictionary containing analysis results
        """
        behavioral_data = BehavioralData(treatment_times, control_times)

        t_test_results = self.statistical_analyzer.perform_t_test(behavioral_data)
        cohens_d = self.statistical_analyzer.calculate_cohens_d(behavioral_data)
        confidence_interval = self.statistical_analyzer.calculate_confidence_interval(behavioral_data)

        significant = False
        if not np.isnan(t_test_results["p_value"]):
            significant = t_test_results["p_value"] < self.alpha

        results = {
            "treatment_mean": behavioral_data.treatment_mean,
            "control_mean": behavioral_data.control_mean,
            "difference": behavioral_data.difference,
            "treatment_std": behavioral_data.treatment_std,
            "control_std": behavioral_data.control_std,
            "sample_sizes": behavioral_data.sample_sizes,
            "t_statistic": t_test_results["t_statistic"],
            "p_value": t_test_results["p_value"],
            "degrees_of_freedom": t_test_results["degrees_of_freedom"],
            "cohens_d": cohens_d,
            "significant": significant,
            "alpha": self.alpha,
            **confidence_interval,
        }

        return results


def analyze_behavioral_response(*args: Any, **kwargs: Any) -> Dict:
    """
    Analyze behavioral response data.

    This function can be called in multiple ways:
    1. analyze_behavioral_response(treatment, response_times, control_times) - Compare treatment vs control
    2. analyze_behavioral_response(response_data) - Describe a single dataset
    3. analyze_behavioral_response(response_data, control_data) - Compare two datasets

    Args:
        *args: Variable arguments depending on call pattern
        **kwargs: Additional keyword arguments

    Returns:
        Without a control, only the original sample's mean, sample standard
        deviation, size and label are returned. Comparisons require a control.

    Raises:
        ValueError: If inputs are invalid
    """
    if len(args) == 1 and isinstance(args[0], np.ndarray):
        response_data = args[0]
        if response_data.ndim == 2 and response_data.shape[0] >= 2:
            treatment_times = response_data[0].tolist()
            control_times = response_data[1].tolist()
            treatment = "Matrix data"
        elif response_data.ndim == 1:
            treatment_times = response_data.tolist()
            control_times = []
            treatment = "Single dataset"
        else:
            raise ValueError("Invalid response data shape")

    elif len(args) == 2:
        if isinstance(args[0], str) and isinstance(args[1], list):
            treatment = args[0]
            treatment_times = args[1]
            control_times = []
        elif isinstance(args[0], np.ndarray) and isinstance(args[1], np.ndarray):
            treatment_times = args[0].tolist()
            control_times = args[1].tolist()
            treatment = "Two datasets"
        else:
            raise ValueError("Invalid argument types")

    elif len(args) == 3:
        treatment = args[0]
        treatment_times = args[1]
        control_times = args[2]

    else:
        raise ValueError("Invalid number of arguments")

    if control_times is None or len(control_times) == 0:
        values = np.asarray(treatment_times, dtype=float)
        if values.ndim != 1 or not values.size or not np.isfinite(values).all():
            raise ValueError(f"Expected a nonempty finite response vector, got shape {values.shape}")
        mean = float(values.mean())
        spread = float(values.std(ddof=1)) if values.size > 1 else np.nan
        return {
            "treatment": treatment,
            "sample_sizes": {"treatment": int(values.size)},
            "treatment_mean": mean,
            "treatment_std": spread,
            "mean_response": mean,
            "response_variability": spread,
        }

    # Keep the existing magnitude and offset convention for two-group comparisons.
    treatment_times = [abs(t) + 0.1 for t in treatment_times]
    control_times = [abs(t) + 0.1 for t in control_times]

    analyzer = BehavioralAnalyzer()
    results = analyzer.analyze_response(treatment_times, control_times)

    results["treatment"] = treatment
    results["mean_response"] = results.get("treatment_mean", np.mean(treatment_times))
    results["response_variability"] = results.get("treatment_std", np.std(treatment_times))

    return results


def calculate_power_analysis(*args: Any, **kwargs: Any) -> Dict[str, float]:
    """Calculate statistical power for the comparison.

    Use a two-sided independent-samples t test. For two observed groups,
    use their pooled Cohen's d and actual sizes.
    In the design form, pass a treatment vector, n_subjects per group and a
    standardized effect_size. The vector is retained for API compatibility
    and does not determine the planned effect. Both forms accept alpha.

    sample_size is the smaller group size. required_sample_size is undefined
    because these calls evaluate power without specifying a target power.
    """
    if len(args) == 1 and "n_subjects" in kwargs and "effect_size" in kwargs:
        n1 = n2 = kwargs["n_subjects"]
        if not isinstance(n1, (int, np.integer)) or n1 < 2:
            raise ValueError(f"n_subjects must be an integer of at least 2, got {n1}")
        effect = abs(float(kwargs["effect_size"]))
        if not np.isfinite(effect):
            raise ValueError(f"effect_size must be finite, got {effect}")
    elif len(args) in (2, 3):
        data = BehavioralData(np.asarray(args[0]).tolist(), np.asarray(args[1]).tolist())
        n1, n2 = len(data.treatment_times), len(data.control_times)
        effect = abs(StatisticalAnalyzer().calculate_cohens_d(data))
    else:
        raise ValueError("Invalid arguments")

    alpha = float(args[2] if len(args) == 3 else kwargs.get("alpha", 0.05))
    if not 0 < alpha < 1:
        raise ValueError(f"alpha must lie between zero and one, got {alpha}")

    power = np.nan
    if np.isfinite(effect):
        df = n1 + n2 - 2
        critical = stats.t.isf(alpha / 2, df)
        noncentrality = effect / np.sqrt(1 / n1 + 1 / n2)
        power = stats.nct.cdf(-critical, df, noncentrality) + stats.nct.sf(
            critical, df, noncentrality
        )

    return {
        "power": float(power),
        "effect_size": float(effect),
        "sample_size": min(n1, n2),
        "required_sample_size": np.nan,
        "alpha": alpha,
    }


def calculate_response_statistics(*args, **kwargs) -> Dict[str, float]:
    """
    Calculate comprehensive statistics for behavioral response data.

    This function can be called in multiple ways:
    1. calculate_response_statistics(response_data, time_points) - Full data with time points
    2. calculate_response_statistics(response_data) - Generate time points automatically

    Args:
        *args: Variable arguments depending on call pattern
        **kwargs: Additional keyword arguments including baseline_period

    Returns:
        Dictionary with response statistics
    """
    baseline_period = kwargs.get("baseline_period", 0.0)

    if len(args) == 1:
        response_data = args[0]
        n_points = len(response_data)
        time_points = np.linspace(0, 1.0, n_points)
    elif len(args) == 2:
        response_data = args[0]
        time_points = args[1]
    else:
        raise ValueError("Invalid number of arguments")
    if baseline_period > 0:
        baseline_mask = time_points <= baseline_period
        baseline_response = np.mean(response_data[baseline_mask])
    else:
        baseline_response = 0.0

    relative_response = response_data - baseline_response

    mean_response = np.mean(relative_response)
    std_response = np.std(relative_response)
    max_response = np.max(relative_response)
    min_response = np.min(relative_response)

    max_response_time = time_points[np.argmax(relative_response)]
    min_response_time = time_points[np.argmin(relative_response)]

    response_range = max_response - min_response
    response_variance = np.var(relative_response)

    signal_power = np.var(relative_response)
    noise_power = np.var(response_data[response_data < np.percentile(response_data, 25)])
    snr = signal_power / (noise_power + 1e-12)

    return {
        "mean": float(mean_response),
        "mean_response": float(mean_response),
        "std": float(std_response),
        "std_response": float(std_response),
        "max": float(max_response),
        "max_response": float(max_response),
        "min": float(min_response),
        "min_response": float(min_response),
        "response_range": float(response_range),
        "response_variance": float(response_variance),
        "max_response_time": float(max_response_time),
        "min_response_time": float(min_response_time),
        "signal_to_noise_ratio": float(snr),
        "baseline_response": float(baseline_response),
    }
