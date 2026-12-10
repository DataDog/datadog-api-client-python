# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDatasetFormat(ModelSimple):
    """
    The format of the records of a benchmark dataset.

    :param value: Must be one of ["mooncake_trace", "weka_trace"].
    :type value: str
    """

    allowed_values = {
        "mooncake_trace",
        "weka_trace",
    }
    MOONCAKE_TRACE: ClassVar["GpuBenchmarkDatasetFormat"]
    WEKA_TRACE: ClassVar["GpuBenchmarkDatasetFormat"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDatasetFormat.MOONCAKE_TRACE = GpuBenchmarkDatasetFormat("mooncake_trace")
GpuBenchmarkDatasetFormat.WEKA_TRACE = GpuBenchmarkDatasetFormat("weka_trace")
