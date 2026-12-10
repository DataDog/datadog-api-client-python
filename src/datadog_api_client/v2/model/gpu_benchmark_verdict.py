# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkVerdict(ModelSimple):
    """
    A run against the run it is compared with: a `regression` if a headline number got significantly worse, an `improvement` if at least one got better and none worse, `neutral` if all are within noise, `not_comparable` if a run has no results or the settings differ.

    :param value: Must be one of ["improvement", "regression", "neutral", "not_comparable"].
    :type value: str
    """

    allowed_values = {
        "improvement",
        "regression",
        "neutral",
        "not_comparable",
    }
    IMPROVEMENT: ClassVar["GpuBenchmarkVerdict"]
    REGRESSION: ClassVar["GpuBenchmarkVerdict"]
    NEUTRAL: ClassVar["GpuBenchmarkVerdict"]
    NOT_COMPARABLE: ClassVar["GpuBenchmarkVerdict"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkVerdict.IMPROVEMENT = GpuBenchmarkVerdict("improvement")
GpuBenchmarkVerdict.REGRESSION = GpuBenchmarkVerdict("regression")
GpuBenchmarkVerdict.NEUTRAL = GpuBenchmarkVerdict("neutral")
GpuBenchmarkVerdict.NOT_COMPARABLE = GpuBenchmarkVerdict("not_comparable")
