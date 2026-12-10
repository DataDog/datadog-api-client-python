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
    from datadog_api_client.v2.model.gpu_benchmark_sweep_result_kind import GpuBenchmarkSweepResultKind


class GpuBenchmarkSweepResult(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_result_kind import GpuBenchmarkSweepResultKind

        return {
            "concurrency": (int,),
            "kind": (GpuBenchmarkSweepResultKind,),
        }

    attribute_map = {
        "concurrency": "concurrency",
        "kind": "kind",
    }

    def __init__(self_, kind: GpuBenchmarkSweepResultKind, concurrency: Union[int, UnsetType] = unset, **kwargs):
        """
        The highest concurrency within the targets.

        :param concurrency: The highest concurrency within the targets. Omitted when the kind is ``none``.
        :type concurrency: int, optional

        :param kind: Outcome of a sweep: ``found`` (a level above the result failed), ``reached_max`` (the highest level tried passed, so the result is a lower bound) or ``none`` (even the lowest level failed).
        :type kind: GpuBenchmarkSweepResultKind
        """
        if concurrency is not unset:
            kwargs["concurrency"] = concurrency
        super().__init__(kwargs)

        self_.kind = kind
