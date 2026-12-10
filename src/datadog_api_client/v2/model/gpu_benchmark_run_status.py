# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkRunStatus(ModelSimple):
    """
    Status of a run. `queued`, `applying`, `running` and `collecting` are in progress; `completed`, `cancelled`, `failed`, `invalid` and `timeout` are final.

    :param value: Must be one of ["queued", "applying", "running", "collecting", "completed", "cancelled", "failed", "invalid", "timeout"].
    :type value: str
    """

    allowed_values = {
        "queued",
        "applying",
        "running",
        "collecting",
        "completed",
        "cancelled",
        "failed",
        "invalid",
        "timeout",
    }
    QUEUED: ClassVar["GpuBenchmarkRunStatus"]
    APPLYING: ClassVar["GpuBenchmarkRunStatus"]
    RUNNING: ClassVar["GpuBenchmarkRunStatus"]
    COLLECTING: ClassVar["GpuBenchmarkRunStatus"]
    COMPLETED: ClassVar["GpuBenchmarkRunStatus"]
    CANCELLED: ClassVar["GpuBenchmarkRunStatus"]
    FAILED: ClassVar["GpuBenchmarkRunStatus"]
    INVALID: ClassVar["GpuBenchmarkRunStatus"]
    TIMEOUT: ClassVar["GpuBenchmarkRunStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkRunStatus.QUEUED = GpuBenchmarkRunStatus("queued")
GpuBenchmarkRunStatus.APPLYING = GpuBenchmarkRunStatus("applying")
GpuBenchmarkRunStatus.RUNNING = GpuBenchmarkRunStatus("running")
GpuBenchmarkRunStatus.COLLECTING = GpuBenchmarkRunStatus("collecting")
GpuBenchmarkRunStatus.COMPLETED = GpuBenchmarkRunStatus("completed")
GpuBenchmarkRunStatus.CANCELLED = GpuBenchmarkRunStatus("cancelled")
GpuBenchmarkRunStatus.FAILED = GpuBenchmarkRunStatus("failed")
GpuBenchmarkRunStatus.INVALID = GpuBenchmarkRunStatus("invalid")
GpuBenchmarkRunStatus.TIMEOUT = GpuBenchmarkRunStatus("timeout")
