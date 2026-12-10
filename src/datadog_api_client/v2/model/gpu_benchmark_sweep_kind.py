# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkSweepKind(ModelSimple):
    """
    Kind of sweep. `search` finds the highest concurrency whose share of requests within the targets reaches `goodput_threshold`, and needs targets; `curve` runs every concurrency in `concurrency_levels`.

    :param value: Must be one of ["search", "curve"].
    :type value: str
    """

    allowed_values = {
        "search",
        "curve",
    }
    SEARCH: ClassVar["GpuBenchmarkSweepKind"]
    CURVE: ClassVar["GpuBenchmarkSweepKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkSweepKind.SEARCH = GpuBenchmarkSweepKind("search")
GpuBenchmarkSweepKind.CURVE = GpuBenchmarkSweepKind("curve")
