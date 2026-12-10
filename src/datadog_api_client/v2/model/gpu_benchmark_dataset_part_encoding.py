# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDatasetPartEncoding(ModelSimple):
    """
    The encoding of an uploaded part, `gzip` when the part was sent gzipped, `identity` otherwise.

    :param value: Must be one of ["gzip", "identity"].
    :type value: str
    """

    allowed_values = {
        "gzip",
        "identity",
    }
    GZIP: ClassVar["GpuBenchmarkDatasetPartEncoding"]
    IDENTITY: ClassVar["GpuBenchmarkDatasetPartEncoding"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDatasetPartEncoding.GZIP = GpuBenchmarkDatasetPartEncoding("gzip")
GpuBenchmarkDatasetPartEncoding.IDENTITY = GpuBenchmarkDatasetPartEncoding("identity")
