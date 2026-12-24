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
    from datadog_api_client.v1_20270101.model.heat_grid_sort_aggregation import HeatGridSortAggregation
    from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder
    from datadog_api_client.v1_20270101.model.flat_sort_by_value_property import FlatSortByValueProperty


class FlatSortByValue(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.heat_grid_sort_aggregation import HeatGridSortAggregation
        from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder
        from datadog_api_client.v1_20270101.model.flat_sort_by_value_property import FlatSortByValueProperty

        return {
            "aggregation": (HeatGridSortAggregation,),
            "order": (QuerySortOrder,),
            "_property": (FlatSortByValueProperty,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "order": "order",
        "_property": "property",
    }

    def __init__(
        self_, aggregation: HeatGridSortAggregation, order: QuerySortOrder, _property: FlatSortByValueProperty, **kwargs
    ):
        """
        Flat Sort By Value.

        :param aggregation: Heat Grid Sort Aggregation.
        :type aggregation: HeatGridSortAggregation

        :param order: Query Sort Order.
        :type order: QuerySortOrder

        :param _property: Flat Sort By Value Property.
        :type _property: FlatSortByValueProperty
        """
        super().__init__(kwargs)

        self_.aggregation = aggregation
        self_.order = order
        self_._property = _property
