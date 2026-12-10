# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_attributes import (
        GpuBenchmarkSweepComparisonAttributes,
    )
    from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_type import GpuBenchmarkSweepComparisonType


class GpuBenchmarkSweepComparisonData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_attributes import (
            GpuBenchmarkSweepComparisonAttributes,
        )
        from datadog_api_client.v2.model.gpu_benchmark_sweep_comparison_type import GpuBenchmarkSweepComparisonType

        return {
            "attributes": (GpuBenchmarkSweepComparisonAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkSweepComparisonType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: GpuBenchmarkSweepComparisonAttributes,
        id: UUID,
        type: GpuBenchmarkSweepComparisonType,
        **kwargs,
    ):
        """
        A sweep compared step by step. Its ID is the sweep's.

        :param attributes: A sweep compared step by step, matching steps by concurrency.
        :type attributes: GpuBenchmarkSweepComparisonAttributes

        :param id: ID of the sweep.
        :type id: UUID

        :param type: Type of the GPU benchmark sweep comparison resource.
        :type type: GpuBenchmarkSweepComparisonType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
