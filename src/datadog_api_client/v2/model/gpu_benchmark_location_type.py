# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkLocationType(ModelSimple):
    """
    Where runs execute: `datadog` sends traffic from Datadog's infrastructure to a public endpoint; `cluster` runs a Kubernetes Job in your cluster, through the Private Action Runner of its Cluster Agent.

    :param value: If omitted defaults to "datadog". Must be one of ["datadog", "cluster"].
    :type value: str
    """

    allowed_values = {
        "datadog",
        "cluster",
    }
    DATADOG: ClassVar["GpuBenchmarkLocationType"]
    CLUSTER: ClassVar["GpuBenchmarkLocationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkLocationType.DATADOG = GpuBenchmarkLocationType("datadog")
GpuBenchmarkLocationType.CLUSTER = GpuBenchmarkLocationType("cluster")
