# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_comparability import GpuBenchmarkComparability
    from datadog_api_client.v2.model.gpu_benchmark_deployment_setting_diff import GpuBenchmarkDeploymentSettingDiff
    from datadog_api_client.v2.model.gpu_benchmark_metric_delta import GpuBenchmarkMetricDelta
    from datadog_api_client.v2.model.gpu_benchmark_setting_diff import GpuBenchmarkSettingDiff
    from datadog_api_client.v2.model.gpu_benchmark_comparison_source import GpuBenchmarkComparisonSource
    from datadog_api_client.v2.model.gpu_benchmark_verdict import GpuBenchmarkVerdict


class GpuBenchmarkSweepComparisonStep(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_comparability import GpuBenchmarkComparability
        from datadog_api_client.v2.model.gpu_benchmark_deployment_setting_diff import GpuBenchmarkDeploymentSettingDiff
        from datadog_api_client.v2.model.gpu_benchmark_metric_delta import GpuBenchmarkMetricDelta
        from datadog_api_client.v2.model.gpu_benchmark_setting_diff import GpuBenchmarkSettingDiff
        from datadog_api_client.v2.model.gpu_benchmark_comparison_source import GpuBenchmarkComparisonSource
        from datadog_api_client.v2.model.gpu_benchmark_verdict import GpuBenchmarkVerdict

        return {
            "comparability": (GpuBenchmarkComparability,),
            "concurrency": (int,),
            "cross_benchmark": (bool,),
            "deployment_settings": ([GpuBenchmarkDeploymentSettingDiff],),
            "metrics": ([GpuBenchmarkMetricDelta],),
            "run_id": (UUID,),
            "settings": ([GpuBenchmarkSettingDiff],),
            "source": (GpuBenchmarkComparisonSource,),
            "verdict": (GpuBenchmarkVerdict,),
            "verdict_reason": (str,),
            "with_run_id": (UUID,),
        }

    attribute_map = {
        "comparability": "comparability",
        "concurrency": "concurrency",
        "cross_benchmark": "cross_benchmark",
        "deployment_settings": "deployment_settings",
        "metrics": "metrics",
        "run_id": "run_id",
        "settings": "settings",
        "source": "source",
        "verdict": "verdict",
        "verdict_reason": "verdict_reason",
        "with_run_id": "with_run_id",
    }

    def __init__(
        self_,
        comparability: GpuBenchmarkComparability,
        concurrency: int,
        cross_benchmark: bool,
        metrics: List[GpuBenchmarkMetricDelta],
        run_id: UUID,
        settings: List[GpuBenchmarkSettingDiff],
        source: GpuBenchmarkComparisonSource,
        verdict: GpuBenchmarkVerdict,
        with_run_id: UUID,
        deployment_settings: Union[List[GpuBenchmarkDeploymentSettingDiff], none_type, UnsetType] = unset,
        verdict_reason: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A step of a sweep compared with another run at the same concurrency.

        :param comparability: Whether two runs measure the same thing. `settings_changed`: a field of the run definition differs; across benchmarks, only the workload and the request body count. `source_changed`: the settings match, but only one of the runs was imported, so they were measured from different networks.
        :type comparability: GpuBenchmarkComparability

        :param concurrency: The step's concurrency.
        :type concurrency: int

        :param cross_benchmark: Whether the runs belong to different benchmarks.
        :type cross_benchmark: bool

        :param deployment_settings: The settings of the deployments' start captures that differ, matching groups by role. Null when either run has no capture. They never make the runs not comparable.
        :type deployment_settings: [GpuBenchmarkDeploymentSettingDiff], none_type, optional

        :param metrics: Deltas of the headline numbers.
        :type metrics: [GpuBenchmarkMetricDelta]

        :param run_id: The step's run.
        :type run_id: UUID

        :param settings: The fields of the run definition that differ.
        :type settings: [GpuBenchmarkSettingDiff]

        :param source: How the run compared with was picked: ``requested`` with ``with`` , the benchmark's pinned ``baseline`` , or the ``previous`` completed run with the same definition.
        :type source: GpuBenchmarkComparisonSource

        :param verdict: A run against the run it is compared with: a ``regression`` if a headline number got significantly worse, an ``improvement`` if at least one got better and none worse, ``neutral`` if all are within noise, ``not_comparable`` if a run has no results or the settings differ.
        :type verdict: GpuBenchmarkVerdict

        :param verdict_reason: Why the verdict is not_comparable, or the metrics behind it.
        :type verdict_reason: str, optional

        :param with_run_id: The run compared with.
        :type with_run_id: UUID
        """
        if deployment_settings is not unset:
            kwargs["deployment_settings"] = deployment_settings
        if verdict_reason is not unset:
            kwargs["verdict_reason"] = verdict_reason
        super().__init__(kwargs)

        self_.comparability = comparability
        self_.concurrency = concurrency
        self_.cross_benchmark = cross_benchmark
        self_.metrics = metrics
        self_.run_id = run_id
        self_.settings = settings
        self_.source = source
        self_.verdict = verdict
        self_.with_run_id = with_run_id
