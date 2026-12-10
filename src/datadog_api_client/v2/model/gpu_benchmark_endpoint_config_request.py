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
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_data import GpuBenchmarkEndpointConfigData


class GpuBenchmarkEndpointConfigRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_data import GpuBenchmarkEndpointConfigData

        return {
            "data": (GpuBenchmarkEndpointConfigData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GpuBenchmarkEndpointConfigData, **kwargs):
        """
        Request to declare a run's endpoint configuration.

        :param data: A declared endpoint configuration.
        :type data: GpuBenchmarkEndpointConfigData
        """
        super().__init__(kwargs)

        self_.data = data
