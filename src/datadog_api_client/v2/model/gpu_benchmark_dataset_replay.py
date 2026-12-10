# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkDatasetReplay(ModelSimple):
    """
    How a dataset is replayed: `concurrency` has `concurrency` users replay its sessions, honoring their recorded delays; `timestamps` sends each request at its recorded time, with `concurrency` as a cap and no warm-up, and needs a dataset whose records all have a timestamp.

    :param value: If omitted defaults to "concurrency". Must be one of ["concurrency", "timestamps"].
    :type value: str
    """

    allowed_values = {
        "concurrency",
        "timestamps",
    }
    CONCURRENCY: ClassVar["GpuBenchmarkDatasetReplay"]
    TIMESTAMPS: ClassVar["GpuBenchmarkDatasetReplay"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkDatasetReplay.CONCURRENCY = GpuBenchmarkDatasetReplay("concurrency")
GpuBenchmarkDatasetReplay.TIMESTAMPS = GpuBenchmarkDatasetReplay("timestamps")
