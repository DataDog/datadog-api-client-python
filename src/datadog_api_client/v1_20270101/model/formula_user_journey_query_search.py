# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class FormulaUserJourneyQuerySearch(ModelComposed):
    def __init__(self, **kwargs):
        """
        Formula User Journey Query Search.

        :param expression: Expression defines the relationship of nodes using the Graph query syntax, e.g. "node1 -> node2"
        :type expression: str

        :param filters: Filter configuration for graph and journey queries.
        :type filters: GraphQuerySearchFilters, optional

        :param join_keys: Join keys for graph and journey queries.
        :type join_keys: GraphQuerySearchJoinKeys, optional

        :param nodes: Each node contains a key-value pair, where the key is a unique identifier and the value is its corresponding data.
        :type nodes: {str: (str,)}

        :param node_objects: node_objects - each node represents a step; key is a unique identifier of step and value is its corresponding data
        :type node_objects: UserJourneySearchNodes

        :param step_aliases: Step aliases.
        :type step_aliases: {str: (str,)}, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.graph_query_search import GraphQuerySearch
        from datadog_api_client.v1_20270101.model.user_journey_search import UserJourneySearch

        return {
            "oneOf": [
                GraphQuerySearch,
                UserJourneySearch,
            ],
        }
