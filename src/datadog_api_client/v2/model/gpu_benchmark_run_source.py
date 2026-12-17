# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkRunSource(ModelSimple):
    """
    Who ran the run: `datadog` from Datadog's infrastructure, `cluster` in your cluster through its Private Action Runner, or `imported`: run by you and imported from its AIPerf summary.

    :param value: Must be one of ["datadog", "cluster", "imported"].
    :type value: str
    """

    allowed_values = {
        "datadog",
        "cluster",
        "imported",
    }
    DATADOG: ClassVar["GpuBenchmarkRunSource"]
    CLUSTER: ClassVar["GpuBenchmarkRunSource"]
    IMPORTED: ClassVar["GpuBenchmarkRunSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkRunSource.DATADOG = GpuBenchmarkRunSource("datadog")
GpuBenchmarkRunSource.CLUSTER = GpuBenchmarkRunSource("cluster")
GpuBenchmarkRunSource.IMPORTED = GpuBenchmarkRunSource("imported")
