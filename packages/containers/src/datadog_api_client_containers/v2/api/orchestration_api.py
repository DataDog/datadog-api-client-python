# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    UnsetType,
    unset,
)
from datadog_api_client_containers.v2.model.cluster_autoscaling_recommendations_response import (
    ClusterAutoscalingRecommendationsResponse,
)
from datadog_api_client_containers.version import __version__

_USER_AGENT = package_user_agent("containers", __version__)


class OrchestrationApi:
    """
    Read periodic instance type recommendations for Kubernetes clusters.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._get_cluster_autoscaling_periodic_recommendations_endpoint = _Endpoint(
            settings={
                "response_type": (ClusterAutoscalingRecommendationsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/kubernetes/autoscaling/clusters/{cluster_name}/recommendations/periodic",
                "operation_id": "get_cluster_autoscaling_periodic_recommendations",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "cluster_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "cluster_name",
                    "location": "path",
                },
                "filter_cluster_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[cluster_id]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

    def get_cluster_autoscaling_periodic_recommendations(
        self,
        cluster_name: str,
        *,
        filter_cluster_id: Union[str, UnsetType] = unset,
    ) -> ClusterAutoscalingRecommendationsResponse:
        """Get periodic cluster autoscaling recommendations.

        Returns the latest periodic instance type recommendations for a Kubernetes cluster. If more than one visible cluster has the requested name, the request returns a conflict response listing the candidate cluster IDs. Repeat the request with the desired cluster's ID in the ``filter[cluster_id]`` query parameter. A cluster that is not visible to the caller returns an empty data array.

        :param cluster_name: The Kubernetes cluster name.
        :type cluster_name: str
        :param filter_cluster_id: Specify as ``?filter[cluster_id]=<cluster-id>`` to disambiguate clusters that share a name.
        :type filter_cluster_id: str, optional
        :rtype: ClusterAutoscalingRecommendationsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["cluster_name"] = cluster_name

        if filter_cluster_id is not unset:
            kwargs["filter_cluster_id"] = filter_cluster_id

        return self._get_cluster_autoscaling_periodic_recommendations_endpoint.call_with_http_info(**kwargs)
