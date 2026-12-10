# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_metric_significance import GpuBenchmarkMetricSignificance


class GpuBenchmarkMetricDelta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_metric_significance import GpuBenchmarkMetricSignificance

        return {
            "base": (float,),
            "better": (bool,),
            "delta_pct": (float,),
            "higher_is_better": (bool,),
            "metric": (str,),
            "p_value": (float,),
            "significance": (GpuBenchmarkMetricSignificance,),
            "value": (float,),
        }

    attribute_map = {
        "base": "base",
        "better": "better",
        "delta_pct": "delta_pct",
        "higher_is_better": "higher_is_better",
        "metric": "metric",
        "p_value": "p_value",
        "significance": "significance",
        "value": "value",
    }

    def __init__(
        self_,
        higher_is_better: bool,
        metric: str,
        base: Union[float, UnsetType] = unset,
        better: Union[bool, UnsetType] = unset,
        delta_pct: Union[float, UnsetType] = unset,
        p_value: Union[float, UnsetType] = unset,
        significance: Union[GpuBenchmarkMetricSignificance, UnsetType] = unset,
        value: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        One headline number of both runs. ``base`` is the run compared with.

        :param base: The value of the run compared with.
        :type base: float, optional

        :param better: Whether the change is an improvement. Omitted when it is within noise.
        :type better: bool, optional

        :param delta_pct: (value − base) ÷ base, in percent.
        :type delta_pct: float, optional

        :param higher_is_better: Whether a higher value is better, as for throughput, or worse, as for latency.
        :type higher_is_better: bool

        :param metric: The metric: ``ttft_p50_ms`` , ``itl_p90_ms`` , ``interactivity_p50`` (1000 ÷ time per output token), ``output_token_throughput`` , ``session_e2e_p50_s`` , ``cost_per_million_output_tokens_usd`` and others.
        :type metric: str

        :param p_value: The p-value of the Welch t-test, for means.
        :type p_value: float, optional

        :param significance: Whether a delta is beyond noise: the Welch t-test (p < 0.05) for means, a 2% band otherwise.
        :type significance: GpuBenchmarkMetricSignificance, optional

        :param value: The value of the run.
        :type value: float, optional
        """
        if base is not unset:
            kwargs["base"] = base
        if better is not unset:
            kwargs["better"] = better
        if delta_pct is not unset:
            kwargs["delta_pct"] = delta_pct
        if p_value is not unset:
            kwargs["p_value"] = p_value
        if significance is not unset:
            kwargs["significance"] = significance
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)

        self_.higher_is_better = higher_is_better
        self_.metric = metric
