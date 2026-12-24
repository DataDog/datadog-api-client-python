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
    from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder


class ListStreamSort(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder

        return {
            "column": (str,),
            "order": (QuerySortOrder,),
        }

    attribute_map = {
        "column": "column",
        "order": "order",
    }

    def __init__(self_, column: str, order: QuerySortOrder, **kwargs):
        """
        List Stream Sort.

        :param column: Column configuration.
        :type column: str

        :param order: Query Sort Order.
        :type order: QuerySortOrder
        """
        super().__init__(kwargs)

        self_.column = column
        self_.order = order
