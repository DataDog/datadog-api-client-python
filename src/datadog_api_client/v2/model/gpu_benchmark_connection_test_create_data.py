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
    from datadog_api_client.v2.model.gpu_benchmark_connection_test_create_attributes import (
        GpuBenchmarkConnectionTestCreateAttributes,
    )
    from datadog_api_client.v2.model.gpu_benchmark_connection_test_type import GpuBenchmarkConnectionTestType


class GpuBenchmarkConnectionTestCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_connection_test_create_attributes import (
            GpuBenchmarkConnectionTestCreateAttributes,
        )
        from datadog_api_client.v2.model.gpu_benchmark_connection_test_type import GpuBenchmarkConnectionTestType

        return {
            "attributes": (GpuBenchmarkConnectionTestCreateAttributes,),
            "type": (GpuBenchmarkConnectionTestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: GpuBenchmarkConnectionTestCreateAttributes, type: GpuBenchmarkConnectionTestType, **kwargs
    ):
        """
        A connection test to run.

        :param attributes: The endpoint to test, as a benchmark would define it. The benchmark need not exist.
        :type attributes: GpuBenchmarkConnectionTestCreateAttributes

        :param type: Type of the GPU benchmark connection test resource.
        :type type: GpuBenchmarkConnectionTestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
