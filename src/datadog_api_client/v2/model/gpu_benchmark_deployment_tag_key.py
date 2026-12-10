# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDeploymentTagKey(ModelSimple):
    """
    The tag that names a model deployment.

    :param value: Must be one of ["dynamo_graph_deployment", "app", "service"].
    :type value: str
    """

    allowed_values = {
        "dynamo_graph_deployment",
        "app",
        "service",
    }
    DYNAMO_GRAPH_DEPLOYMENT: ClassVar["GpuBenchmarkDeploymentTagKey"]
    APP: ClassVar["GpuBenchmarkDeploymentTagKey"]
    SERVICE: ClassVar["GpuBenchmarkDeploymentTagKey"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDeploymentTagKey.DYNAMO_GRAPH_DEPLOYMENT = GpuBenchmarkDeploymentTagKey("dynamo_graph_deployment")
GpuBenchmarkDeploymentTagKey.APP = GpuBenchmarkDeploymentTagKey("app")
GpuBenchmarkDeploymentTagKey.SERVICE = GpuBenchmarkDeploymentTagKey("service")
