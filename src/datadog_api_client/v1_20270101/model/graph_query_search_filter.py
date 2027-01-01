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
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.comparator import Comparator
    from datadog_api_client.v1_20270101.model.graph_target import GraphTarget
    from datadog_api_client.v1_20270101.model.graph_target_node import GraphTargetNode
    from datadog_api_client.v1_20270101.model.graph_target_path import GraphTargetPath


class GraphQuerySearchFilter(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.comparator import Comparator
        from datadog_api_client.v1_20270101.model.graph_target import GraphTarget

        return {
            "name": (str,),
            "operator": (Comparator,),
            "target": (GraphTarget,),
            "value": (float,),
        }

    attribute_map = {
        "name": "name",
        "operator": "operator",
        "target": "target",
        "value": "value",
    }

    def __init__(
        self_,
        name: str,
        operator: Comparator,
        value: float,
        target: Union[GraphTarget, GraphTargetNode, GraphTargetPath, UnsetType] = unset,
        **kwargs,
    ):
        """
        Graph Query Search Filter.

        :param name: Can be fake facet name, e.g. _dd.e2e_duration_ms
        :type name: str

        :param operator: Comparator.
        :type operator: Comparator

        :param target: Targets either a specific step or a path between steps in a funnel analysis for FormulaGraphQuery ``compute`` or ``group_by``.

            Use this for flexible queries that focus on either individual steps or transitions between them in the graph.
        :type target: GraphTarget, optional

        :param value: Target or threshold value.
        :type value: float
        """
        if target is not unset:
            kwargs["target"] = target
        super().__init__(kwargs)

        self_.name = name
        self_.operator = operator
        self_.value = value
