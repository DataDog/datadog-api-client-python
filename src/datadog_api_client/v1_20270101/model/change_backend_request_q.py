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
    from datadog_api_client.v1_20270101.model.change_type_options import ChangeTypeOptions
    from datadog_api_client.v1_20270101.model.compare_to_options import CompareToOptions
    from datadog_api_client.v1_20270101.model.order_by_options import OrderByOptions
    from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder


class ChangeBackendRequestQ(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.change_type_options import ChangeTypeOptions
        from datadog_api_client.v1_20270101.model.compare_to_options import CompareToOptions
        from datadog_api_client.v1_20270101.model.order_by_options import OrderByOptions
        from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder

        return {
            "change_type": (ChangeTypeOptions,),
            "compare_to": (CompareToOptions,),
            "increase_good": (bool,),
            "limit": (float,),
            "order_by": (OrderByOptions,),
            "order_dir": (QuerySortOrder,),
            "q": (str,),
            "show_present": (bool,),
        }

    attribute_map = {
        "change_type": "change_type",
        "compare_to": "compare_to",
        "increase_good": "increase_good",
        "limit": "limit",
        "order_by": "order_by",
        "order_dir": "order_dir",
        "q": "q",
        "show_present": "show_present",
    }

    def __init__(
        self_,
        q: str,
        change_type: Union[ChangeTypeOptions, UnsetType] = unset,
        compare_to: Union[CompareToOptions, UnsetType] = unset,
        increase_good: Union[bool, UnsetType] = unset,
        limit: Union[float, UnsetType] = unset,
        order_by: Union[OrderByOptions, UnsetType] = unset,
        order_dir: Union[QuerySortOrder, UnsetType] = unset,
        show_present: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Change Backend Request Q.

        :param change_type: Change Type Options.
        :type change_type: ChangeTypeOptions, optional

        :param compare_to: Compare To Options.
        :type compare_to: CompareToOptions, optional

        :param increase_good: Increase good.
        :type increase_good: bool, optional

        :param limit: Limits the number of rows shown in the Change widget's table UI.
            This is applied after all the change calculations done in the widget code
            unlike any query or request-level limits.
        :type limit: float, optional

        :param order_by: Order By Options.
        :type order_by: OrderByOptions, optional

        :param order_dir: Query Sort Order.
        :type order_dir: QuerySortOrder, optional

        :param q: Query definition. Deprecated - Use ``queries`` and ``formulas`` instead.
        :type q: str

        :param show_present: Show present.
        :type show_present: bool, optional
        """
        if change_type is not unset:
            kwargs["change_type"] = change_type
        if compare_to is not unset:
            kwargs["compare_to"] = compare_to
        if increase_good is not unset:
            kwargs["increase_good"] = increase_good
        if limit is not unset:
            kwargs["limit"] = limit
        if order_by is not unset:
            kwargs["order_by"] = order_by
        if order_dir is not unset:
            kwargs["order_dir"] = order_dir
        if show_present is not unset:
            kwargs["show_present"] = show_present
        super().__init__(kwargs)

        self_.q = q
