# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_run_attributes import GpuBenchmarkRunAttributes
    from datadog_api_client.v2.model.gpu_benchmark_run_type import GpuBenchmarkRunType


class GpuBenchmarkRunData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_run_attributes import GpuBenchmarkRunAttributes
        from datadog_api_client.v2.model.gpu_benchmark_run_type import GpuBenchmarkRunType

        return {
            "attributes": (GpuBenchmarkRunAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkRunType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: GpuBenchmarkRunAttributes, id: UUID, type: GpuBenchmarkRunType, **kwargs):
        """
        A run of a GPU benchmark.

        :param attributes: Attributes of a GPU benchmark run. The endpoint, location, workload, deployment, tags and GPUs are the benchmark's when the run started.
        :type attributes: GpuBenchmarkRunAttributes

        :param id: ID of the run.
        :type id: UUID

        :param type: Type of the GPU benchmark run resource.
        :type type: GpuBenchmarkRunType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
