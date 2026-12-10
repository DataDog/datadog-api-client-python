# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkConfigGroupRole(ModelSimple):
    """
    Role of a group of workers of the deployment.

    :param value: Must be one of ["aggregated", "prefill", "decode", "frontend"].
    :type value: str
    """

    allowed_values = {
        "aggregated",
        "prefill",
        "decode",
        "frontend",
    }
    AGGREGATED: ClassVar["GpuBenchmarkConfigGroupRole"]
    PREFILL: ClassVar["GpuBenchmarkConfigGroupRole"]
    DECODE: ClassVar["GpuBenchmarkConfigGroupRole"]
    FRONTEND: ClassVar["GpuBenchmarkConfigGroupRole"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkConfigGroupRole.AGGREGATED = GpuBenchmarkConfigGroupRole("aggregated")
GpuBenchmarkConfigGroupRole.PREFILL = GpuBenchmarkConfigGroupRole("prefill")
GpuBenchmarkConfigGroupRole.DECODE = GpuBenchmarkConfigGroupRole("decode")
GpuBenchmarkConfigGroupRole.FRONTEND = GpuBenchmarkConfigGroupRole("frontend")
