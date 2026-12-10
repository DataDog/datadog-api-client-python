# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_dataset_part_attributes import GpuBenchmarkDatasetPartAttributes
    from datadog_api_client.v2.model.gpu_benchmark_dataset_part_type import GpuBenchmarkDatasetPartType


class GpuBenchmarkDatasetPart(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_part_attributes import GpuBenchmarkDatasetPartAttributes
        from datadog_api_client.v2.model.gpu_benchmark_dataset_part_type import GpuBenchmarkDatasetPartType

        return {
            "attributes": (GpuBenchmarkDatasetPartAttributes,),
            "id": (str,),
            "type": (GpuBenchmarkDatasetPartType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: GpuBenchmarkDatasetPartAttributes, id: str, type: GpuBenchmarkDatasetPartType, **kwargs
    ):
        """
        An uploaded part of a benchmark dataset.

        :param attributes: Attributes of an uploaded benchmark dataset part.
        :type attributes: GpuBenchmarkDatasetPartAttributes

        :param id: The ID of the part, the dataset ID and the part number joined by a colon.
        :type id: str

        :param type: The JSON:API type of an uploaded benchmark dataset part.
        :type type: GpuBenchmarkDatasetPartType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
