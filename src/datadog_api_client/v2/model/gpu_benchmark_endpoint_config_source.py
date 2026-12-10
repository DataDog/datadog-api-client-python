# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkEndpointConfigSource(ModelSimple):
    """
    Where the declared configuration came from: written by hand (`declared`), or read from the Baseten API (`baseten_api`).

    :param value: Must be one of ["declared", "baseten_api"].
    :type value: str
    """

    allowed_values = {
        "declared",
        "baseten_api",
    }
    DECLARED: ClassVar["GpuBenchmarkEndpointConfigSource"]
    BASETEN_API: ClassVar["GpuBenchmarkEndpointConfigSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkEndpointConfigSource.DECLARED = GpuBenchmarkEndpointConfigSource("declared")
GpuBenchmarkEndpointConfigSource.BASETEN_API = GpuBenchmarkEndpointConfigSource("baseten_api")
