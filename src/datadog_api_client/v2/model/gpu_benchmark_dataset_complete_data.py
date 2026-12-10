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
    from datadog_api_client.v2.model.gpu_benchmark_dataset_complete_attributes import (
        GpuBenchmarkDatasetCompleteAttributes,
    )
    from datadog_api_client.v2.model.gpu_benchmark_dataset_type import GpuBenchmarkDatasetType


class GpuBenchmarkDatasetCompleteData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_complete_attributes import (
            GpuBenchmarkDatasetCompleteAttributes,
        )
        from datadog_api_client.v2.model.gpu_benchmark_dataset_type import GpuBenchmarkDatasetType

        return {
            "attributes": (GpuBenchmarkDatasetCompleteAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkDatasetType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: GpuBenchmarkDatasetCompleteAttributes, id: UUID, type: GpuBenchmarkDatasetType, **kwargs
    ):
        """
        Data to complete a benchmark dataset upload.

        :param attributes: Attributes to complete a benchmark dataset upload with.
        :type attributes: GpuBenchmarkDatasetCompleteAttributes

        :param id: The ID of the dataset, which must match the one in the path.
        :type id: UUID

        :param type: The JSON:API type of a benchmark dataset.
        :type type: GpuBenchmarkDatasetType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
