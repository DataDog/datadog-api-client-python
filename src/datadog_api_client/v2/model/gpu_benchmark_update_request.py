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
    from datadog_api_client.v2.model.gpu_benchmark_update_data import GpuBenchmarkUpdateData


class GpuBenchmarkUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_update_data import GpuBenchmarkUpdateData

        return {
            "data": (GpuBenchmarkUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GpuBenchmarkUpdateData, **kwargs):
        """
        Request to update a GPU benchmark.

        :param data: Changes to a GPU benchmark.
        :type data: GpuBenchmarkUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
