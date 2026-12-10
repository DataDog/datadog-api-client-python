# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkComparisonSource(ModelSimple):
    """
    How the run compared with was picked: `requested` with `with`, the benchmark's pinned `baseline`, or the `previous` completed run with the same definition.

    :param value: Must be one of ["requested", "baseline", "previous"].
    :type value: str
    """

    allowed_values = {
        "requested",
        "baseline",
        "previous",
    }
    REQUESTED: ClassVar["GpuBenchmarkComparisonSource"]
    BASELINE: ClassVar["GpuBenchmarkComparisonSource"]
    PREVIOUS: ClassVar["GpuBenchmarkComparisonSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkComparisonSource.REQUESTED = GpuBenchmarkComparisonSource("requested")
GpuBenchmarkComparisonSource.BASELINE = GpuBenchmarkComparisonSource("baseline")
GpuBenchmarkComparisonSource.PREVIOUS = GpuBenchmarkComparisonSource("previous")
