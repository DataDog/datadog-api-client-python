# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_comparability import GpuBenchmarkComparability
    from datadog_api_client.v2.model.gpu_benchmark_metric_delta import GpuBenchmarkMetricDelta
    from datadog_api_client.v2.model.gpu_benchmark_comparison_source import GpuBenchmarkComparisonSource
    from datadog_api_client.v2.model.gpu_benchmark_verdict import GpuBenchmarkVerdict


class GpuBenchmarkRunVerdict(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_comparability import GpuBenchmarkComparability
        from datadog_api_client.v2.model.gpu_benchmark_metric_delta import GpuBenchmarkMetricDelta
        from datadog_api_client.v2.model.gpu_benchmark_comparison_source import GpuBenchmarkComparisonSource
        from datadog_api_client.v2.model.gpu_benchmark_verdict import GpuBenchmarkVerdict

        return {
            "comparability": (GpuBenchmarkComparability,),
            "compared_with_run_id": (UUID,),
            "cross_benchmark": (bool,),
            "metrics": ([GpuBenchmarkMetricDelta],),
            "reason": (str,),
            "source": (GpuBenchmarkComparisonSource,),
            "verdict": (GpuBenchmarkVerdict,),
        }

    attribute_map = {
        "comparability": "comparability",
        "compared_with_run_id": "compared_with_run_id",
        "cross_benchmark": "cross_benchmark",
        "metrics": "metrics",
        "reason": "reason",
        "source": "source",
        "verdict": "verdict",
    }

    def __init__(
        self_,
        comparability: GpuBenchmarkComparability,
        compared_with_run_id: UUID,
        cross_benchmark: bool,
        metrics: List[GpuBenchmarkMetricDelta],
        source: GpuBenchmarkComparisonSource,
        verdict: GpuBenchmarkVerdict,
        reason: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The run compared with its benchmark's baseline or previous run. Only returned with a single run that has results.

        :param comparability: Whether two runs measure the same thing. `settings_changed`: a field of the run definition differs; across benchmarks, only the workload and the request body count. `source_changed`: the settings match, but only one of the runs was imported, so they were measured from different networks.
        :type comparability: GpuBenchmarkComparability

        :param compared_with_run_id: The run compared with.
        :type compared_with_run_id: UUID

        :param cross_benchmark: Whether the run compared with belongs to another benchmark.
        :type cross_benchmark: bool

        :param metrics: Deltas of the headline numbers.
        :type metrics: [GpuBenchmarkMetricDelta]

        :param reason: Why the verdict is not_comparable, or the metrics behind it.
        :type reason: str, optional

        :param source: How the run compared with was picked: ``requested`` with ``with`` , the benchmark's pinned ``baseline`` , or the ``previous`` completed run with the same definition.
        :type source: GpuBenchmarkComparisonSource

        :param verdict: A run against the run it is compared with: a ``regression`` if a headline number got significantly worse, an ``improvement`` if at least one got better and none worse, ``neutral`` if all are within noise, ``not_comparable`` if a run has no results or the settings differ.
        :type verdict: GpuBenchmarkVerdict
        """
        if reason is not unset:
            kwargs["reason"] = reason
        super().__init__(kwargs)

        self_.comparability = comparability
        self_.compared_with_run_id = compared_with_run_id
        self_.cross_benchmark = cross_benchmark
        self_.metrics = metrics
        self_.source = source
        self_.verdict = verdict
