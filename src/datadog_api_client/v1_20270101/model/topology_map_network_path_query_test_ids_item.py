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
    from datadog_api_client.v1_20270101.model.topology_map_network_path_query_test_ids_item_id_type import (
        TopologyMapNetworkPathQueryTestIdsItemIdType,
    )


class TopologyMapNetworkPathQueryTestIdsItem(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.topology_map_network_path_query_test_ids_item_id_type import (
            TopologyMapNetworkPathQueryTestIdsItemIdType,
        )

        return {
            "id_type": (TopologyMapNetworkPathQueryTestIdsItemIdType,),
            "value": (str,),
        }

    attribute_map = {
        "id_type": "id_type",
        "value": "value",
    }

    def __init__(self_, id_type: TopologyMapNetworkPathQueryTestIdsItemIdType, value: str, **kwargs):
        """
        Topology Map Network Path Query Test Ids Item.

        :param id_type: Topology Map Network Path Query Test Ids Item Id Type.
        :type id_type: TopologyMapNetworkPathQueryTestIdsItemIdType

        :param value: Value.
        :type value: str
        """
        super().__init__(kwargs)

        self_.id_type = id_type
        self_.value = value
