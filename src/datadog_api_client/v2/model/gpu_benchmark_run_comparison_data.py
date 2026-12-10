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
    from datadog_api_client.v2.model.gpu_benchmark_run_comparison_attributes import GpuBenchmarkRunComparisonAttributes
    from datadog_api_client.v2.model.gpu_benchmark_run_comparison_type import GpuBenchmarkRunComparisonType


class GpuBenchmarkRunComparisonData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_run_comparison_attributes import (
            GpuBenchmarkRunComparisonAttributes,
        )
        from datadog_api_client.v2.model.gpu_benchmark_run_comparison_type import GpuBenchmarkRunComparisonType

        return {
            "attributes": (GpuBenchmarkRunComparisonAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkRunComparisonType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: GpuBenchmarkRunComparisonAttributes, id: UUID, type: GpuBenchmarkRunComparisonType, **kwargs
    ):
        """
        A run compared with another run. Its ID is the run's.

        :param attributes: A run compared with another run.
        :type attributes: GpuBenchmarkRunComparisonAttributes

        :param id: ID of the run.
        :type id: UUID

        :param type: Type of the GPU benchmark run comparison resource.
        :type type: GpuBenchmarkRunComparisonType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
