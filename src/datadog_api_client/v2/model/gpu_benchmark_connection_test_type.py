# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkConnectionTestType(ModelSimple):
    """
    Type of the GPU benchmark connection test resource.

    :param value: If omitted defaults to "gpu_benchmark_connection_tests". Must be one of ["gpu_benchmark_connection_tests"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmark_connection_tests",
    }
    GPU_BENCHMARK_CONNECTION_TESTS: ClassVar["GpuBenchmarkConnectionTestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkConnectionTestType.GPU_BENCHMARK_CONNECTION_TESTS = GpuBenchmarkConnectionTestType(
    "gpu_benchmark_connection_tests"
)
