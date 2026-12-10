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
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_attributes import (
        GpuBenchmarkEndpointConfigAttributes,
    )
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_type import GpuBenchmarkEndpointConfigType


class GpuBenchmarkEndpointConfigData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_attributes import (
            GpuBenchmarkEndpointConfigAttributes,
        )
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_type import GpuBenchmarkEndpointConfigType

        return {
            "attributes": (GpuBenchmarkEndpointConfigAttributes,),
            "id": (UUID,),
            "type": (GpuBenchmarkEndpointConfigType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: GpuBenchmarkEndpointConfigAttributes,
        id: UUID,
        type: GpuBenchmarkEndpointConfigType,
        **kwargs,
    ):
        """
        A declared endpoint configuration.

        :param attributes: How a hosted endpoint was configured during the run.
        :type attributes: GpuBenchmarkEndpointConfigAttributes

        :param id: ID of the run, which must match the run ID in the path. A mismatch returns 400.
        :type id: UUID

        :param type: Declared endpoint configuration resource type.
        :type type: GpuBenchmarkEndpointConfigType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
