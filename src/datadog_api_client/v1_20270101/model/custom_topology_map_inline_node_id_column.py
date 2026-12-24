# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.custom_topology_map_inline_node_id_column_id import (
        CustomTopologyMapInlineNodeIdColumnId,
    )
    from datadog_api_client.v1_20270101.model.custom_topology_map_inline_string_column_kind import (
        CustomTopologyMapInlineStringColumnKind,
    )


class CustomTopologyMapInlineNodeIdColumn(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.custom_topology_map_inline_node_id_column_id import (
            CustomTopologyMapInlineNodeIdColumnId,
        )
        from datadog_api_client.v1_20270101.model.custom_topology_map_inline_string_column_kind import (
            CustomTopologyMapInlineStringColumnKind,
        )

        return {
            "id": (CustomTopologyMapInlineNodeIdColumnId,),
            "kind": (CustomTopologyMapInlineStringColumnKind,),
            "values": ([str],),
        }

    attribute_map = {
        "id": "id",
        "kind": "kind",
        "values": "values",
    }

    def __init__(
        self_,
        id: CustomTopologyMapInlineNodeIdColumnId,
        kind: CustomTopologyMapInlineStringColumnKind,
        values: List[str],
        **kwargs,
    ):
        """
        ID column of a table containing nodes.

        Each value is a node's ID.

        :param id: Unique identifier.
        :type id: CustomTopologyMapInlineNodeIdColumnId

        :param kind: String column kind discriminator for custom topology map columns.
        :type kind: CustomTopologyMapInlineStringColumnKind

        :param values: Values.
        :type values: [str]
        """
        super().__init__(kwargs)

        self_.id = id
        self_.kind = kind
        self_.values = values
