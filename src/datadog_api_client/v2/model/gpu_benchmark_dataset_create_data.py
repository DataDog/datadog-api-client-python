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
    from datadog_api_client.v2.model.gpu_benchmark_dataset_create_attributes import GpuBenchmarkDatasetCreateAttributes
    from datadog_api_client.v2.model.gpu_benchmark_dataset_type import GpuBenchmarkDatasetType


class GpuBenchmarkDatasetCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_create_attributes import (
            GpuBenchmarkDatasetCreateAttributes,
        )
        from datadog_api_client.v2.model.gpu_benchmark_dataset_type import GpuBenchmarkDatasetType

        return {
            "attributes": (GpuBenchmarkDatasetCreateAttributes,),
            "type": (GpuBenchmarkDatasetType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: GpuBenchmarkDatasetCreateAttributes, type: GpuBenchmarkDatasetType, **kwargs):
        """
        Data to create a benchmark dataset.

        :param attributes: Attributes to create a benchmark dataset with.
        :type attributes: GpuBenchmarkDatasetCreateAttributes

        :param type: The JSON:API type of a benchmark dataset.
        :type type: GpuBenchmarkDatasetType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
