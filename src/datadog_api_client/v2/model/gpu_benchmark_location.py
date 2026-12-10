# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_location_type import GpuBenchmarkLocationType


class GpuBenchmarkLocation(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_location_type import GpuBenchmarkLocationType

        return {
            "orch_cluster_id": (UUID,),
            "type": (GpuBenchmarkLocationType,),
        }

    attribute_map = {
        "orch_cluster_id": "orch_cluster_id",
        "type": "type",
    }

    def __init__(self_, type: GpuBenchmarkLocationType, orch_cluster_id: Union[UUID, UnsetType] = unset, **kwargs):
        """
        Where runs execute. Part of the run definition.

        :param orch_cluster_id: The cluster's ID in Datadog's Kubernetes orchestrator data. Required when the type is ``cluster`` , and not allowed otherwise.
        :type orch_cluster_id: UUID, optional

        :param type: Where runs execute: ``datadog`` sends traffic from Datadog's infrastructure to a public endpoint; ``cluster`` runs a Kubernetes Job in your cluster, through the Private Action Runner of its Cluster Agent.
        :type type: GpuBenchmarkLocationType
        """
        if orch_cluster_id is not unset:
            kwargs["orch_cluster_id"] = orch_cluster_id
        super().__init__(kwargs)

        self_.type = type
