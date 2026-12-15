# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_product_analytics.v2.model.product_analytics_sankey_aggregated_node_type import (
        ProductAnalyticsSankeyAggregatedNodeType,
    )


class ProductAnalyticsSankeyAggregatedNode(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_sankey_aggregated_node_type import (
            ProductAnalyticsSankeyAggregatedNodeType,
        )

        return {
            "id": (str,),
            "incoming_value": (int,),
            "name": (str,),
            "outgoing_value": (int,),
            "type": (ProductAnalyticsSankeyAggregatedNodeType,),
            "value": (int,),
        }

    attribute_map = {
        "id": "id",
        "incoming_value": "incoming_value",
        "name": "name",
        "outgoing_value": "outgoing_value",
        "type": "type",
        "value": "value",
    }

    def __init__(
        self_,
        id: Union[str, UnsetType] = unset,
        incoming_value: Union[int, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        outgoing_value: Union[int, UnsetType] = unset,
        type: Union[ProductAnalyticsSankeyAggregatedNodeType, UnsetType] = unset,
        value: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        One of the nodes rolled up into an aggregated node, retained so the roll-up can be broken down.

        :param id: Unique identifier for the node.
        :type id: str, optional

        :param incoming_value: Number of sessions entering the node.
        :type incoming_value: int, optional

        :param name: The facet value the node represents.
        :type name: str, optional

        :param outgoing_value: Number of sessions leaving the node.
        :type outgoing_value: int, optional

        :param type: The resource type identifier for a node rolled up into an aggregated node.
        :type type: ProductAnalyticsSankeyAggregatedNodeType, optional

        :param value: Number of sessions passing through the node.
        :type value: int, optional
        """
        if id is not unset:
            kwargs["id"] = id
        if incoming_value is not unset:
            kwargs["incoming_value"] = incoming_value
        if name is not unset:
            kwargs["name"] = name
        if outgoing_value is not unset:
            kwargs["outgoing_value"] = outgoing_value
        if type is not unset:
            kwargs["type"] = type
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)
