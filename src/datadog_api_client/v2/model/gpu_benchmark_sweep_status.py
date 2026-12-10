# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkSweepStatus(ModelSimple):
    """
    Status of a sweep.

    :param value: Must be one of ["queued", "running", "completed", "cancelled", "failed"].
    :type value: str
    """

    allowed_values = {
        "queued",
        "running",
        "completed",
        "cancelled",
        "failed",
    }
    QUEUED: ClassVar["GpuBenchmarkSweepStatus"]
    RUNNING: ClassVar["GpuBenchmarkSweepStatus"]
    COMPLETED: ClassVar["GpuBenchmarkSweepStatus"]
    CANCELLED: ClassVar["GpuBenchmarkSweepStatus"]
    FAILED: ClassVar["GpuBenchmarkSweepStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkSweepStatus.QUEUED = GpuBenchmarkSweepStatus("queued")
GpuBenchmarkSweepStatus.RUNNING = GpuBenchmarkSweepStatus("running")
GpuBenchmarkSweepStatus.COMPLETED = GpuBenchmarkSweepStatus("completed")
GpuBenchmarkSweepStatus.CANCELLED = GpuBenchmarkSweepStatus("cancelled")
GpuBenchmarkSweepStatus.FAILED = GpuBenchmarkSweepStatus("failed")
