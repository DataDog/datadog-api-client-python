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
    from datadog_api_client.v1_20270101.model.graph_target_node_type import GraphTargetNodeType


class GraphTargetNode(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.graph_target_node_type import GraphTargetNodeType

        return {
            "type": (GraphTargetNodeType,),
            "value": (str,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(self_, type: GraphTargetNodeType, value: str, **kwargs):
        """
        Targets a specific step in a funnel analysis for FormulaGraphQuery ``compute`` or ``group_by``.
        Used for both user journey and APM trace queries.
        Example: For funnel analysis, compute the conversion rate for a single step, such as the "Add to Cart" step in an e-commerce funnel.

        :param type: Type discriminator.
        :type type: GraphTargetNodeType

        :param value: Value.
        :type value: str
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
