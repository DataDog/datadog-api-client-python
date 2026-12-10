# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDatasetPartType(ModelSimple):
    """
    The JSON:API type of an uploaded benchmark dataset part.

    :param value: If omitted defaults to "gpu_benchmark_dataset_parts". Must be one of ["gpu_benchmark_dataset_parts"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmark_dataset_parts",
    }
    GPU_BENCHMARK_DATASET_PARTS: ClassVar["GpuBenchmarkDatasetPartType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDatasetPartType.GPU_BENCHMARK_DATASET_PARTS = GpuBenchmarkDatasetPartType("gpu_benchmark_dataset_parts")
