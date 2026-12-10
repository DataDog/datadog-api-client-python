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
    from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_step import GpuBenchmarkSweepComparisonStep


class GpuBenchmarkSweepComparisonAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_step import GpuBenchmarkSweepComparisonStep

        return {
            "steps": ([GpuBenchmarkSweepComparisonStep],),
            "with_sweep_id": (UUID,),
        }

    attribute_map = {
        "steps": "steps",
        "with_sweep_id": "with_sweep_id",
    }

    def __init__(
        self_, steps: List[GpuBenchmarkSweepComparisonStep], with_sweep_id: Union[UUID, UnsetType] = unset, **kwargs
    ):
        """
        A sweep compared step by step, matching steps by concurrency.

        :param steps: One comparison per completed step that has a run to compare with.
        :type steps: [GpuBenchmarkSweepComparisonStep]

        :param with_sweep_id: The sweep compared with, when one was requested.
        :type with_sweep_id: UUID, optional
        """
        if with_sweep_id is not unset:
            kwargs["with_sweep_id"] = with_sweep_id
        super().__init__(kwargs)

        self_.steps = steps
