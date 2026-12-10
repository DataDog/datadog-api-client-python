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
    from datadog_api_client.v2.model.gpu_benchmark_run_comparison_data import GpuBenchmarkRunComparisonData


class GpuBenchmarkRunComparisonResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_run_comparison_data import GpuBenchmarkRunComparisonData

        return {
            "data": (GpuBenchmarkRunComparisonData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GpuBenchmarkRunComparisonData, **kwargs):
        """
        A GPU benchmark run compared with another run.

        :param data: A run compared with another run. Its ID is the run's.
        :type data: GpuBenchmarkRunComparisonData
        """
        super().__init__(kwargs)

        self_.data = data
