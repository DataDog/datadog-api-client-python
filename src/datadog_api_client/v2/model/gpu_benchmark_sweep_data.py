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
    from datadog_api_client.v2.model.gpu_benchmark_sweep_attributes import GpuBenchmarkSweepAttributes
    from datadog_api_client.v2.model.gpu_benchmark_sweep_type import GpuBenchmarkSweepType


class GpuBenchmarkSweepData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_attributes import GpuBenchmarkSweepAttributes
        from datadog_api_client.v2.model.gpu_benchmark_sweep_type import GpuBenchmarkSweepType

        return {
            "attributes": (GpuBenchmarkSweepAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkSweepType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: GpuBenchmarkSweepAttributes, id: UUID, type: GpuBenchmarkSweepType, **kwargs):
        """
        A load sweep: runs of a benchmark at several concurrency levels, one after another.

        :param attributes: Attributes of a load sweep. The targets are the benchmark's when the sweep started.
        :type attributes: GpuBenchmarkSweepAttributes

        :param id: ID of the sweep.
        :type id: UUID

        :param type: Type of the GPU benchmark sweep resource.
        :type type: GpuBenchmarkSweepType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
