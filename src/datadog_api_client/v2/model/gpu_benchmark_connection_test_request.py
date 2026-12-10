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
    from datadog_api_client.v2.model.gpu_benchmark_connection_test_create_data import (
        GpuBenchmarkConnectionTestCreateData,
    )


class GpuBenchmarkConnectionTestRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_connection_test_create_data import (
            GpuBenchmarkConnectionTestCreateData,
        )

        return {
            "data": (GpuBenchmarkConnectionTestCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GpuBenchmarkConnectionTestCreateData, **kwargs):
        """
        Request to test the connection to an endpoint.

        :param data: A connection test to run.
        :type data: GpuBenchmarkConnectionTestCreateData
        """
        super().__init__(kwargs)

        self_.data = data
