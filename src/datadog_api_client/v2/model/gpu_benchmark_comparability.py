# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkComparability(ModelSimple):
    """
    Whether two runs measure the same thing. `settings_changed`: a field of the run definition differs; across benchmarks, only the workload and the request body count.

    :param value: Must be one of ["comparable", "settings_changed"].
    :type value: str
    """

    allowed_values = {
        "comparable",
        "settings_changed",
    }
    COMPARABLE: ClassVar["GpuBenchmarkComparability"]
    SETTINGS_CHANGED: ClassVar["GpuBenchmarkComparability"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkComparability.COMPARABLE = GpuBenchmarkComparability("comparable")
GpuBenchmarkComparability.SETTINGS_CHANGED = GpuBenchmarkComparability("settings_changed")
