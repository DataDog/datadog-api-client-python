# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkRunComparisonType(ModelSimple):
    """
    Type of the GPU benchmark run comparison resource.

    :param value: If omitted defaults to "gpu_benchmark_run_comparisons". Must be one of ["gpu_benchmark_run_comparisons"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmark_run_comparisons",
    }
    GPU_BENCHMARK_RUN_COMPARISONS: ClassVar["GpuBenchmarkRunComparisonType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkRunComparisonType.GPU_BENCHMARK_RUN_COMPARISONS = GpuBenchmarkRunComparisonType(
    "gpu_benchmark_run_comparisons"
)
