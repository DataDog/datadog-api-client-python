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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_cost import GpuBenchmarkCost
    from datadog_api_client.v2.model.gpu_benchmark_run_status import GpuBenchmarkRunStatus
    from datadog_api_client.v2.model.gpu_benchmark_run_summary import GpuBenchmarkRunSummary


class GpuBenchmarkSweepStep(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_cost import GpuBenchmarkCost
        from datadog_api_client.v2.model.gpu_benchmark_run_status import GpuBenchmarkRunStatus
        from datadog_api_client.v2.model.gpu_benchmark_run_summary import GpuBenchmarkRunSummary

        return {
            "concurrency": (int,),
            "cost": (GpuBenchmarkCost,),
            "gpu_count": (int,),
            "passed": (bool,),
            "run_id": (UUID,),
            "status": (GpuBenchmarkRunStatus,),
            "summary": (GpuBenchmarkRunSummary,),
        }

    attribute_map = {
        "concurrency": "concurrency",
        "cost": "cost",
        "gpu_count": "gpu_count",
        "passed": "passed",
        "run_id": "run_id",
        "status": "status",
        "summary": "summary",
    }

    def __init__(
        self_,
        concurrency: int,
        run_id: UUID,
        status: GpuBenchmarkRunStatus,
        cost: Union[GpuBenchmarkCost, UnsetType] = unset,
        gpu_count: Union[int, UnsetType] = unset,
        passed: Union[bool, UnsetType] = unset,
        summary: Union[GpuBenchmarkRunSummary, UnsetType] = unset,
        **kwargs,
    ):
        """
        One run of a sweep.

        :param concurrency: Concurrency of the step.
        :type concurrency: int

        :param cost: Estimated cost of the GPUs serving the run, at the run's load: every GPU of the
            deployment as the run started (or else the benchmark's declared GPUs) counts for the
            whole time, and input tokens, CPU, networking, storage and idle time are left out. Set
            only when every GPU has a price: the benchmark's ``gpu.hour_price_usd`` , a Cloud Cost
            Management catalog price, or a list price. Computed when the run is read, so price updates
            apply to past runs.
        :type cost: GpuBenchmarkCost, optional

        :param gpu_count: Number of GPUs of the deployment when the run started, from its configuration, or else from the benchmark's declared ``gpu.count`` when the run has no captured configuration.
        :type gpu_count: int, optional

        :param passed: Whether the step met the targets. Omitted until the run has a result, and on a sweep without targets.
        :type passed: bool, optional

        :param run_id: ID of the step's run.
        :type run_id: UUID

        :param status: Status of a run. ``queued`` , ``applying`` , ``running`` and ``collecting`` are in progress; ``completed`` , ``cancelled`` , ``failed`` , ``invalid`` and ``timeout`` are final.
        :type status: GpuBenchmarkRunStatus

        :param summary: Results of a run, once recorded: latencies in milliseconds, throughput per second.
        :type summary: GpuBenchmarkRunSummary, optional
        """
        if cost is not unset:
            kwargs["cost"] = cost
        if gpu_count is not unset:
            kwargs["gpu_count"] = gpu_count
        if passed is not unset:
            kwargs["passed"] = passed
        if summary is not unset:
            kwargs["summary"] = summary
        super().__init__(kwargs)

        self_.concurrency = concurrency
        self_.run_id = run_id
        self_.status = status
