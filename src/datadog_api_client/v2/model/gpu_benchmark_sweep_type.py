# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkSweepType(ModelSimple):
    """
    Type of the GPU benchmark sweep resource.

    :param value: If omitted defaults to "gpu_benchmark_sweeps". Must be one of ["gpu_benchmark_sweeps"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmark_sweeps",
    }
    GPU_BENCHMARK_SWEEPS: ClassVar["GpuBenchmarkSweepType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkSweepType.GPU_BENCHMARK_SWEEPS = GpuBenchmarkSweepType("gpu_benchmark_sweeps")
