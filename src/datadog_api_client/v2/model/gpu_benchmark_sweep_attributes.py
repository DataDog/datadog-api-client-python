# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_sweep_kind import GpuBenchmarkSweepKind
    from datadog_api_client.v2.model.gpu_benchmark_sweep_result import GpuBenchmarkSweepResult
    from datadog_api_client.v2.model.gpu_benchmark_sweep_status import GpuBenchmarkSweepStatus
    from datadog_api_client.v2.model.gpu_benchmark_sweep_step import GpuBenchmarkSweepStep
    from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets


class GpuBenchmarkSweepAttributes(ModelNormal):
    validations = {
        "concurrency_levels": {
            "max_items": 16,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_kind import GpuBenchmarkSweepKind
        from datadog_api_client.v2.model.gpu_benchmark_sweep_result import GpuBenchmarkSweepResult
        from datadog_api_client.v2.model.gpu_benchmark_sweep_status import GpuBenchmarkSweepStatus
        from datadog_api_client.v2.model.gpu_benchmark_sweep_step import GpuBenchmarkSweepStep
        from datadog_api_client.v2.model.gpu_benchmark_targets import GpuBenchmarkTargets

        return {
            "benchmark_id": (UUID,),
            "cancel_requested_at": (datetime,),
            "concurrency_levels": ([int],),
            "created_at": (datetime,),
            "created_by": (str,),
            "definition_version": (int,),
            "finished_at": (datetime,),
            "goodput_threshold": (float,),
            "kind": (GpuBenchmarkSweepKind,),
            "max_concurrency": (int,),
            "min_concurrency": (int,),
            "reason": (str,),
            "result": (GpuBenchmarkSweepResult,),
            "status": (GpuBenchmarkSweepStatus,),
            "steps": ([GpuBenchmarkSweepStep],),
            "targets": (GpuBenchmarkTargets,),
            "updated_at": (datetime,),
        }

    attribute_map = {
        "benchmark_id": "benchmark_id",
        "cancel_requested_at": "cancel_requested_at",
        "concurrency_levels": "concurrency_levels",
        "created_at": "created_at",
        "created_by": "created_by",
        "definition_version": "definition_version",
        "finished_at": "finished_at",
        "goodput_threshold": "goodput_threshold",
        "kind": "kind",
        "max_concurrency": "max_concurrency",
        "min_concurrency": "min_concurrency",
        "reason": "reason",
        "result": "result",
        "status": "status",
        "steps": "steps",
        "targets": "targets",
        "updated_at": "updated_at",
    }

    def __init__(
        self_,
        benchmark_id: UUID,
        created_at: datetime,
        created_by: str,
        definition_version: int,
        goodput_threshold: float,
        kind: GpuBenchmarkSweepKind,
        status: GpuBenchmarkSweepStatus,
        updated_at: datetime,
        cancel_requested_at: Union[datetime, UnsetType] = unset,
        concurrency_levels: Union[List[int], UnsetType] = unset,
        finished_at: Union[datetime, UnsetType] = unset,
        max_concurrency: Union[int, UnsetType] = unset,
        min_concurrency: Union[int, UnsetType] = unset,
        reason: Union[str, UnsetType] = unset,
        result: Union[GpuBenchmarkSweepResult, UnsetType] = unset,
        steps: Union[List[GpuBenchmarkSweepStep], UnsetType] = unset,
        targets: Union[GpuBenchmarkTargets, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a load sweep. The targets are the benchmark's when the sweep started.

        :param benchmark_id: ID of the benchmark.
        :type benchmark_id: UUID

        :param cancel_requested_at: When a cancel of the sweep was requested.
        :type cancel_requested_at: datetime, optional

        :param concurrency_levels: Concurrency levels, ascending and without repeats.
        :type concurrency_levels: [int], optional

        :param created_at: When the sweep started.
        :type created_at: datetime

        :param created_by: UUID of the user who started the sweep.
        :type created_by: str

        :param definition_version: Version of the benchmark's run definition the sweep used.
        :type definition_version: int

        :param finished_at: When the sweep reached a final status.
        :type finished_at: datetime, optional

        :param goodput_threshold: Share of requests within the targets a step needs to pass.
        :type goodput_threshold: float

        :param kind: Kind of sweep. ``search`` finds the highest concurrency whose share of requests within the targets reaches ``goodput_threshold`` , and needs targets; ``curve`` runs every concurrency in ``concurrency_levels``.
        :type kind: GpuBenchmarkSweepKind

        :param max_concurrency: Highest concurrency of a search.
        :type max_concurrency: int, optional

        :param min_concurrency: Lowest concurrency of a search.
        :type min_concurrency: int, optional

        :param reason: Why the sweep failed.
        :type reason: str, optional

        :param result: The highest concurrency within the targets.
        :type result: GpuBenchmarkSweepResult, optional

        :param status: Status of a sweep.
        :type status: GpuBenchmarkSweepStatus

        :param steps: Steps of the sweep. Only returned when getting a single sweep.
        :type steps: [GpuBenchmarkSweepStep], optional

        :param targets: Latency targets. A request within all of them counts as a good request. Zero or omitted means no target.
        :type targets: GpuBenchmarkTargets, optional

        :param updated_at: Last update time.
        :type updated_at: datetime
        """
        if cancel_requested_at is not unset:
            kwargs["cancel_requested_at"] = cancel_requested_at
        if concurrency_levels is not unset:
            kwargs["concurrency_levels"] = concurrency_levels
        if finished_at is not unset:
            kwargs["finished_at"] = finished_at
        if max_concurrency is not unset:
            kwargs["max_concurrency"] = max_concurrency
        if min_concurrency is not unset:
            kwargs["min_concurrency"] = min_concurrency
        if reason is not unset:
            kwargs["reason"] = reason
        if result is not unset:
            kwargs["result"] = result
        if steps is not unset:
            kwargs["steps"] = steps
        if targets is not unset:
            kwargs["targets"] = targets
        super().__init__(kwargs)

        self_.benchmark_id = benchmark_id
        self_.created_at = created_at
        self_.created_by = created_by
        self_.definition_version = definition_version
        self_.goodput_threshold = goodput_threshold
        self_.kind = kind
        self_.status = status
        self_.updated_at = updated_at
