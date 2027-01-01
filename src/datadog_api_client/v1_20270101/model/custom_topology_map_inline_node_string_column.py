# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.custom_topology_map_inline_node_string_column_id import (
        CustomTopologyMapInlineNodeStringColumnId,
    )
    from datadog_api_client.v1_20270101.model.custom_topology_map_inline_string_column_kind import (
        CustomTopologyMapInlineStringColumnKind,
    )


class CustomTopologyMapInlineNodeStringColumn(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.custom_topology_map_inline_node_string_column_id import (
            CustomTopologyMapInlineNodeStringColumnId,
        )
        from datadog_api_client.v1_20270101.model.custom_topology_map_inline_string_column_kind import (
            CustomTopologyMapInlineStringColumnKind,
        )

        return {
            "id": (CustomTopologyMapInlineNodeStringColumnId,),
            "kind": (CustomTopologyMapInlineStringColumnKind,),
            "values": ([str, none_type],),
        }

    attribute_map = {
        "id": "id",
        "kind": "kind",
        "values": "values",
    }

    def __init__(
        self_,
        id: CustomTopologyMapInlineNodeStringColumnId,
        kind: CustomTopologyMapInlineStringColumnKind,
        values: List[str],
        **kwargs,
    ):
        """
        Title/subtitle column of a table containing nodes.

        :param id: Column ID. Must be unique across the whole data table.

            * 'title': bolded text at the top of the node.
            * 'subtitle': smaller text directly below the title.
        :type id: CustomTopologyMapInlineNodeStringColumnId

        :param kind: String column kind discriminator for custom topology map columns.
        :type kind: CustomTopologyMapInlineStringColumnKind

        :param values: Text to put in nodes.

            When null:

            * 'title': the node's title is its 'id'
            * 'subtitle': the node has no subtitle
        :type values: [str, none_type]
        """
        super().__init__(kwargs)

        self_.id = id
        self_.kind = kind
        self_.values = values
