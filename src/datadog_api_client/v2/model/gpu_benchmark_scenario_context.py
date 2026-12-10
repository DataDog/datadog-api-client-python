# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkScenarioContext(ModelSimple):
    """
    Context length of the replayed traces. Use `256k` for endpoints with a context window of about 256k tokens.

    :param value: If omitted defaults to "1m". Must be one of ["1m", "256k"].
    :type value: str
    """

    allowed_values = {
        "1m",
        "256k",
    }
    CONTEXT_1M: ClassVar["GpuBenchmarkScenarioContext"]
    CONTEXT_256K: ClassVar["GpuBenchmarkScenarioContext"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkScenarioContext.CONTEXT_1M = GpuBenchmarkScenarioContext("1m")
GpuBenchmarkScenarioContext.CONTEXT_256K = GpuBenchmarkScenarioContext("256k")
