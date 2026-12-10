# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkConfigCaptureStatus(ModelSimple):
    """
    Whether every source of the configuration was read: `complete`, `partial` (a source could not be read) or `failed` (none could).

    :param value: Must be one of ["complete", "partial", "failed"].
    :type value: str
    """

    allowed_values = {
        "complete",
        "partial",
        "failed",
    }
    COMPLETE: ClassVar["GpuBenchmarkConfigCaptureStatus"]
    PARTIAL: ClassVar["GpuBenchmarkConfigCaptureStatus"]
    FAILED: ClassVar["GpuBenchmarkConfigCaptureStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkConfigCaptureStatus.COMPLETE = GpuBenchmarkConfigCaptureStatus("complete")
GpuBenchmarkConfigCaptureStatus.PARTIAL = GpuBenchmarkConfigCaptureStatus("partial")
GpuBenchmarkConfigCaptureStatus.FAILED = GpuBenchmarkConfigCaptureStatus("failed")
