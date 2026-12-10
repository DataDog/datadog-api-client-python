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
    from datadog_api_client.v2.model.gpu_benchmark_create_attributes import GpuBenchmarkCreateAttributes
    from datadog_api_client.v2.model.gpu_benchmark_type import GpuBenchmarkType


class GpuBenchmarkCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_create_attributes import GpuBenchmarkCreateAttributes
        from datadog_api_client.v2.model.gpu_benchmark_type import GpuBenchmarkType

        return {
            "attributes": (GpuBenchmarkCreateAttributes,),
            "type": (GpuBenchmarkType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: GpuBenchmarkCreateAttributes, type: GpuBenchmarkType, **kwargs):
        """
        A GPU benchmark to create.

        :param attributes: Attributes of a GPU benchmark to create.
        :type attributes: GpuBenchmarkCreateAttributes

        :param type: Type of the GPU benchmark resource.
        :type type: GpuBenchmarkType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
