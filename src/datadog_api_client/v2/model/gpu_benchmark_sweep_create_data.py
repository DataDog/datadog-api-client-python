# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_sweep_create_attributes import GpuBenchmarkSweepCreateAttributes
    from datadog_api_client.v2.model.gpu_benchmark_sweep_type import GpuBenchmarkSweepType


class GpuBenchmarkSweepCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_sweep_create_attributes import GpuBenchmarkSweepCreateAttributes
        from datadog_api_client.v2.model.gpu_benchmark_sweep_type import GpuBenchmarkSweepType

        return {
            "attributes": (GpuBenchmarkSweepCreateAttributes,),
            "type": (GpuBenchmarkSweepType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: GpuBenchmarkSweepCreateAttributes, type: GpuBenchmarkSweepType, **kwargs):
        """
        A sweep to start.

        :param attributes: Attributes of a sweep to start. A search takes a range, a curve its levels.
        :type attributes: GpuBenchmarkSweepCreateAttributes

        :param type: Type of the GPU benchmark sweep resource.
        :type type: GpuBenchmarkSweepType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
