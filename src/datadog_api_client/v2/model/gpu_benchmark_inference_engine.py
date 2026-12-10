# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkInferenceEngine(ModelSimple):
    """
    Inference engine of the deployment.

    :param value: Must be one of ["vllm", "sglang", "trtllm", "unknown"].
    :type value: str
    """

    allowed_values = {
        "vllm",
        "sglang",
        "trtllm",
        "unknown",
    }
    VLLM: ClassVar["GpuBenchmarkInferenceEngine"]
    SGLANG: ClassVar["GpuBenchmarkInferenceEngine"]
    TRTLLM: ClassVar["GpuBenchmarkInferenceEngine"]
    UNKNOWN: ClassVar["GpuBenchmarkInferenceEngine"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkInferenceEngine.VLLM = GpuBenchmarkInferenceEngine("vllm")
GpuBenchmarkInferenceEngine.SGLANG = GpuBenchmarkInferenceEngine("sglang")
GpuBenchmarkInferenceEngine.TRTLLM = GpuBenchmarkInferenceEngine("trtllm")
GpuBenchmarkInferenceEngine.UNKNOWN = GpuBenchmarkInferenceEngine("unknown")
