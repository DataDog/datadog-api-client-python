# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDatasetStatus(ModelSimple):
    """
    The status of a benchmark dataset, `uploading` until its upload completes, then `ready`. A dataset in a cluster has nothing to upload, and is `ready` once created.

    :param value: Must be one of ["uploading", "ready"].
    :type value: str
    """

    allowed_values = {
        "uploading",
        "ready",
    }
    UPLOADING: ClassVar["GpuBenchmarkDatasetStatus"]
    READY: ClassVar["GpuBenchmarkDatasetStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDatasetStatus.UPLOADING = GpuBenchmarkDatasetStatus("uploading")
GpuBenchmarkDatasetStatus.READY = GpuBenchmarkDatasetStatus("ready")
