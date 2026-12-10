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
    from datadog_api_client.v2.model.gpu_benchmark_attributes import GpuBenchmarkAttributes
    from datadog_api_client.v2.model.gpu_benchmark_type import GpuBenchmarkType


class GpuBenchmarkData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_attributes import GpuBenchmarkAttributes
        from datadog_api_client.v2.model.gpu_benchmark_type import GpuBenchmarkType

        return {
            "attributes": (GpuBenchmarkAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: GpuBenchmarkAttributes, id: UUID, type: GpuBenchmarkType, **kwargs):
        """
        A GPU inference benchmark: an endpoint, where runs execute, and the traffic they send.

        :param attributes: Attributes of a GPU benchmark.
        :type attributes: GpuBenchmarkAttributes

        :param id: ID of the benchmark.
        :type id: UUID

        :param type: Type of the GPU benchmark resource.
        :type type: GpuBenchmarkType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
