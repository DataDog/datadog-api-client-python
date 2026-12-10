# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkType(ModelSimple):
    """
    Type of the GPU benchmark resource.

    :param value: If omitted defaults to "gpu_benchmarks". Must be one of ["gpu_benchmarks"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmarks",
    }
    GPU_BENCHMARKS: ClassVar["GpuBenchmarkType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkType.GPU_BENCHMARKS = GpuBenchmarkType("gpu_benchmarks")
