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
    from datadog_api_client.v1_20270101.model.topology_map_network_path_query_data_source import (
        TopologyMapNetworkPathQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.topology_map_network_path_query_test_ids_item import (
        TopologyMapNetworkPathQueryTestIdsItem,
    )


class TopologyMapNetworkPathQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.topology_map_network_path_query_data_source import (
            TopologyMapNetworkPathQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.topology_map_network_path_query_test_ids_item import (
            TopologyMapNetworkPathQueryTestIdsItem,
        )

        return {
            "data_source": (TopologyMapNetworkPathQueryDataSource,),
            "group_bys": ([str],),
            "latency_thresholds": ([float],),
            "query_string": (str,),
            "test_ids": ([TopologyMapNetworkPathQueryTestIdsItem],),
        }

    attribute_map = {
        "data_source": "data_source",
        "group_bys": "group_bys",
        "latency_thresholds": "latency_thresholds",
        "query_string": "query_string",
        "test_ids": "test_ids",
    }

    def __init__(
        self_,
        data_source: TopologyMapNetworkPathQueryDataSource,
        group_bys: List[str],
        latency_thresholds: List[float],
        query_string: str,
        test_ids: Union[List[TopologyMapNetworkPathQueryTestIdsItem], UnsetType] = unset,
        **kwargs,
    ):
        """
        Topology Map Network Path Query.

        :param data_source: Data source for the query.
        :type data_source: TopologyMapNetworkPathQueryDataSource

        :param group_bys: Group bys.
        :type group_bys: [str]

        :param latency_thresholds: Latency thresholds for coloring edges by latency
            Currently supported values are [warning, critical]
        :type latency_thresholds: [float]

        :param query_string: Events syntax query string used for topology map data fetching.
            At read time, the topology map combines this value with a query built
            from any pinned ``test_ids``.
        :type query_string: str

        :param test_ids: Test ids.
        :type test_ids: [TopologyMapNetworkPathQueryTestIdsItem], optional
        """
        if test_ids is not unset:
            kwargs["test_ids"] = test_ids
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.group_bys = group_bys
        self_.latency_thresholds = latency_thresholds
        self_.query_string = query_string
