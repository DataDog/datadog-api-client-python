# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkSweepResultKind(ModelSimple):
    """
    Outcome of a sweep: `found` (a level above the result failed), `reached_max` (the highest level tried passed, so the result is a lower bound) or `none` (even the lowest level failed).

    :param value: Must be one of ["found", "reached_max", "none"].
    :type value: str
    """

    allowed_values = {
        "found",
        "reached_max",
        "none",
    }
    FOUND: ClassVar["GpuBenchmarkSweepResultKind"]
    REACHED_MAX: ClassVar["GpuBenchmarkSweepResultKind"]
    NONE: ClassVar["GpuBenchmarkSweepResultKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkSweepResultKind.FOUND = GpuBenchmarkSweepResultKind("found")
GpuBenchmarkSweepResultKind.REACHED_MAX = GpuBenchmarkSweepResultKind("reached_max")
GpuBenchmarkSweepResultKind.NONE = GpuBenchmarkSweepResultKind("none")
