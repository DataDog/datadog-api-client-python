# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_allocation import (
        ClusterAutoscalingRecommendationAllocation,
    )
    from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_resources import (
        ClusterAutoscalingRecommendationResources,
    )


class ClusterAutoscalingRecommendationAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_allocation import (
            ClusterAutoscalingRecommendationAllocation,
        )
        from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendation_resources import (
            ClusterAutoscalingRecommendationResources,
        )

        return {
            "allocations": ([ClusterAutoscalingRecommendationAllocation],),
            "cloud_provider": (str,),
            "cluster_id": (str,),
            "cluster_name": (str,),
            "current": (ClusterAutoscalingRecommendationResources,),
            "nodepool": (str,),
            "nodepool_spec": (str,),
            "parent_nodepool": (str,),
            "recommended": (ClusterAutoscalingRecommendationResources,),
            "region": (str,),
            "zones": ([str],),
        }

    attribute_map = {
        "allocations": "allocations",
        "cloud_provider": "cloud_provider",
        "cluster_id": "cluster_id",
        "cluster_name": "cluster_name",
        "current": "current",
        "nodepool": "nodepool",
        "nodepool_spec": "nodepool_spec",
        "parent_nodepool": "parent_nodepool",
        "recommended": "recommended",
        "region": "region",
        "zones": "zones",
    }

    def __init__(
        self_,
        allocations: List[ClusterAutoscalingRecommendationAllocation],
        cloud_provider: str,
        cluster_id: str,
        cluster_name: str,
        current: ClusterAutoscalingRecommendationResources,
        nodepool: str,
        nodepool_spec: str,
        recommended: ClusterAutoscalingRecommendationResources,
        region: str,
        zones: List[str],
        parent_nodepool: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The recommended and current capacity for one node pool.

        :param allocations: The instance type allocations in the recommendation.
        :type allocations: [ClusterAutoscalingRecommendationAllocation]

        :param cloud_provider: The cloud provider of the cluster.
        :type cloud_provider: str

        :param cluster_id: The Kubernetes cluster ID.
        :type cluster_id: str

        :param cluster_name: The Kubernetes cluster name.
        :type cluster_name: str

        :param current: Cost, utilization, and capacity values for a node pool configuration.
        :type current: ClusterAutoscalingRecommendationResources

        :param nodepool: The recommended node pool name.
        :type nodepool: str

        :param nodepool_spec: A Karpenter ``karpenter.sh/v1`` NodePool manifest encoded as JSON. The top-level ``metadata`` of the NodePool includes the recommendation version.
        :type nodepool_spec: str

        :param parent_nodepool: The parent node pool name, when this recommendation was derived from another node pool.
        :type parent_nodepool: str, optional

        :param recommended: Cost, utilization, and capacity values for a node pool configuration.
        :type recommended: ClusterAutoscalingRecommendationResources

        :param region: The cloud region of the cluster.
        :type region: str

        :param zones: The cloud availability zones used by the node pool.
        :type zones: [str]
        """
        if parent_nodepool is not unset:
            kwargs["parent_nodepool"] = parent_nodepool
        super().__init__(kwargs)

        self_.allocations = allocations
        self_.cloud_provider = cloud_provider
        self_.cluster_id = cluster_id
        self_.cluster_name = cluster_name
        self_.current = current
        self_.nodepool = nodepool
        self_.nodepool_spec = nodepool_spec
        self_.recommended = recommended
        self_.region = region
        self_.zones = zones
