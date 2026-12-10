# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkSweepComparisonType(ModelSimple):
    """
    Type of the GPU benchmark sweep comparison resource.

    :param value: If omitted defaults to "gpu_benchmark_sweep_comparisons". Must be one of ["gpu_benchmark_sweep_comparisons"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmark_sweep_comparisons",
    }
    GPU_BENCHMARK_SWEEP_COMPARISONS: ClassVar["GpuBenchmarkSweepComparisonType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkSweepComparisonType.GPU_BENCHMARK_SWEEP_COMPARISONS = GpuBenchmarkSweepComparisonType(
    "gpu_benchmark_sweep_comparisons"
)
