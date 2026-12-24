# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.topology_map_data_observability_lineage_query_data_source import (
        TopologyMapDataObservabilityLineageQueryDataSource,
    )


class TopologyMapDataObservabilityLineageQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.topology_map_data_observability_lineage_query_data_source import (
            TopologyMapDataObservabilityLineageQueryDataSource,
        )

        return {
            "data_source": (TopologyMapDataObservabilityLineageQueryDataSource,),
            "downstream_depth": (float,),
            "hidden_platforms_filter": ([str],),
            "query_string": (str,),
            "selected_node_types": ([str],),
            "upstream_depth": (float,),
        }

    attribute_map = {
        "data_source": "data_source",
        "downstream_depth": "downstream_depth",
        "hidden_platforms_filter": "hidden_platforms_filter",
        "query_string": "query_string",
        "selected_node_types": "selected_node_types",
        "upstream_depth": "upstream_depth",
    }

    def __init__(
        self_,
        data_source: TopologyMapDataObservabilityLineageQueryDataSource,
        query_string: str,
        downstream_depth: Union[float, UnsetType] = unset,
        hidden_platforms_filter: Union[List[str], UnsetType] = unset,
        selected_node_types: Union[List[str], UnsetType] = unset,
        upstream_depth: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Topology Map Data Observability Lineage Query.

        :param data_source: Data source for the query.
        :type data_source: TopologyMapDataObservabilityLineageQueryDataSource

        :param downstream_depth: Max number of downstream hops to render from the anchor. Undefined falls back to the default limit (10 currently).
        :type downstream_depth: float, optional

        :param hidden_platforms_filter: List of platform/node-type identifiers to hide on the topology map (for example, ``"snowflake/database_table"`` or ``"dbt/dbt_model"`` ). When omitted, no node types are hidden.
        :type hidden_platforms_filter: [str], optional

        :param query_string: Query string for filtering and anchoring lineage graph nodes.
        :type query_string: str

        :param selected_node_types: Node-type schema IDs selected via the Group by control. Undefined means defaults derived from the hierarchy.
        :type selected_node_types: [str], optional

        :param upstream_depth: Max number of upstream hops to render from the anchor. Undefined falls back to the default limit (10 currently).
        :type upstream_depth: float, optional
        """
        if downstream_depth is not unset:
            kwargs["downstream_depth"] = downstream_depth
        if hidden_platforms_filter is not unset:
            kwargs["hidden_platforms_filter"] = hidden_platforms_filter
        if selected_node_types is not unset:
            kwargs["selected_node_types"] = selected_node_types
        if upstream_depth is not unset:
            kwargs["upstream_depth"] = upstream_depth
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.query_string = query_string
