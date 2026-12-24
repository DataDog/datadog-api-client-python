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
    from datadog_api_client.v1_20270101.model.formula_order_by_group_type import FormulaOrderByGroupType


class FormulaOrderByGroup(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder
        from datadog_api_client.v1_20270101.model.formula_order_by_group_type import FormulaOrderByGroupType

        return {
            "name": (str,),
            "order": (QuerySortOrder,),
            "type": (FormulaOrderByGroupType,),
        }

    attribute_map = {
        "name": "name",
        "order": "order",
        "type": "type",
    }

    def __init__(self_, name: str, order: QuerySortOrder, type: FormulaOrderByGroupType, **kwargs):
        """
        Formula Order By Group.

        :param name: Name.
        :type name: str

        :param order: Query Sort Order.
        :type order: QuerySortOrder

        :param type: Type discriminator.
        :type type: FormulaOrderByGroupType
        """
        super().__init__(kwargs)

        self_.name = name
        self_.order = order
        self_.type = type
