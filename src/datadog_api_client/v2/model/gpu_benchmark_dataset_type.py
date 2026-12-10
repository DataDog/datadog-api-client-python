# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDatasetType(ModelSimple):
    """
    The JSON:API type of a benchmark dataset.

    :param value: If omitted defaults to "gpu_benchmark_datasets". Must be one of ["gpu_benchmark_datasets"].
    :type value: str
    """

    allowed_values = {
        "gpu_benchmark_datasets",
    }
    GPU_BENCHMARK_DATASETS: ClassVar["GpuBenchmarkDatasetType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDatasetType.GPU_BENCHMARK_DATASETS = GpuBenchmarkDatasetType("gpu_benchmark_datasets")
