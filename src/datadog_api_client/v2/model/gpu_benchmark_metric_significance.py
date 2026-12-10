# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkMetricSignificance(ModelSimple):
    """
    Whether a delta is beyond noise: the Welch t-test (p < 0.05) for means, a 2% band otherwise.

    :param value: Must be one of ["significant", "within_noise"].
    :type value: str
    """

    allowed_values = {
        "significant",
        "within_noise",
    }
    SIGNIFICANT: ClassVar["GpuBenchmarkMetricSignificance"]
    WITHIN_NOISE: ClassVar["GpuBenchmarkMetricSignificance"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkMetricSignificance.SIGNIFICANT = GpuBenchmarkMetricSignificance("significant")
GpuBenchmarkMetricSignificance.WITHIN_NOISE = GpuBenchmarkMetricSignificance("within_noise")
