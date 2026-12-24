# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.graph_query_search_filters import GraphQuerySearchFilters
    from datadog_api_client.v1_20270101.model.graph_query_search_join_keys import GraphQuerySearchJoinKeys
    from datadog_api_client.v1_20270101.model.user_journey_search_nodes import UserJourneySearchNodes


class UserJourneySearch(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.graph_query_search_filters import GraphQuerySearchFilters
        from datadog_api_client.v1_20270101.model.graph_query_search_join_keys import GraphQuerySearchJoinKeys
        from datadog_api_client.v1_20270101.model.user_journey_search_nodes import UserJourneySearchNodes

        return {
            "expression": (str,),
            "filters": (GraphQuerySearchFilters,),
            "join_keys": (GraphQuerySearchJoinKeys,),
            "node_objects": (UserJourneySearchNodes,),
            "step_aliases": ({str: (str,)},),
        }

    attribute_map = {
        "expression": "expression",
        "filters": "filters",
        "join_keys": "join_keys",
        "node_objects": "node_objects",
        "step_aliases": "step_aliases",
    }

    def __init__(
        self_,
        expression: str,
        node_objects: UserJourneySearchNodes,
        filters: Union[GraphQuerySearchFilters, UnsetType] = unset,
        join_keys: Union[GraphQuerySearchJoinKeys, UnsetType] = unset,
        step_aliases: Union[Dict[str, str], UnsetType] = unset,
        **kwargs,
    ):
        """
        User Journey Search.

        :param expression: Expression.
        :type expression: str

        :param filters: Filter configuration for graph and journey queries.
        :type filters: GraphQuerySearchFilters, optional

        :param join_keys: Join keys for graph and journey queries.
        :type join_keys: GraphQuerySearchJoinKeys, optional

        :param node_objects: node_objects - each node represents a step; key is a unique identifier of step and value is its corresponding data
        :type node_objects: UserJourneySearchNodes

        :param step_aliases: Step aliases.
        :type step_aliases: {str: (str,)}, optional
        """
        if filters is not unset:
            kwargs["filters"] = filters
        if join_keys is not unset:
            kwargs["join_keys"] = join_keys
        if step_aliases is not unset:
            kwargs["step_aliases"] = step_aliases
        super().__init__(kwargs)

        self_.expression = expression
        self_.node_objects = node_objects
