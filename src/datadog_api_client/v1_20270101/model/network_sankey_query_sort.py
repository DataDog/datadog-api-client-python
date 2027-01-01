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
    from datadog_api_client.v1_20270101.model.network_sankey_query_sort_order import NetworkSankeyQuerySortOrder


class NetworkSankeyQuerySort(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.network_sankey_query_sort_order import NetworkSankeyQuerySortOrder

        return {
            "field": (str,),
            "order": (NetworkSankeyQuerySortOrder,),
        }

    attribute_map = {
        "field": "field",
        "order": "order",
    }

    def __init__(self_, field: str, order: NetworkSankeyQuerySortOrder, **kwargs):
        """
        Sorting configuration for the results.

        :param field: Field.
        :type field: str

        :param order: Network Sankey Query Sort Order.
        :type order: NetworkSankeyQuerySortOrder
        """
        super().__init__(kwargs)

        self_.field = field
        self_.order = order
