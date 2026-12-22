# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_strategy_list_page_type import SignalGroupingStrategyListPageType


class SignalGroupingStrategyListPage(ModelNormal):
    validations = {
        "first_number": {
            "inclusive_maximum": 0,
            "inclusive_minimum": 0,
        },
        "last_number": {
            "inclusive_minimum": 0,
        },
        "number": {
            "inclusive_minimum": 0,
        },
        "size": {
            "inclusive_maximum": 100,
            "inclusive_minimum": 1,
        },
        "total": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_list_page_type import (
            SignalGroupingStrategyListPageType,
        )

        return {
            "first_number": (int,),
            "last_number": (int,),
            "next_number": (int, none_type),
            "number": (int,),
            "prev_number": (int, none_type),
            "size": (int,),
            "total": (int,),
            "type": (SignalGroupingStrategyListPageType,),
        }

    attribute_map = {
        "first_number": "first_number",
        "last_number": "last_number",
        "next_number": "next_number",
        "number": "number",
        "prev_number": "prev_number",
        "size": "size",
        "total": "total",
        "type": "type",
    }

    def __init__(
        self_,
        first_number: int,
        last_number: int,
        next_number: Union[int, none_type],
        number: int,
        prev_number: Union[int, none_type],
        size: int,
        total: int,
        type: SignalGroupingStrategyListPageType,
        **kwargs,
    ):
        """
        Number-based pagination metadata.

        :param first_number: The first available page number.
        :type first_number: int

        :param last_number: The last page number.
        :type last_number: int

        :param next_number: The next page number, or null on the last page.
        :type next_number: int, none_type

        :param number: The current zero-indexed page number.
        :type number: int

        :param prev_number: The previous page number, or null on the first page.
        :type prev_number: int, none_type

        :param size: The requested page size.
        :type size: int

        :param total: The total number of matching strategies.
        :type total: int

        :param type: The pagination style.
        :type type: SignalGroupingStrategyListPageType
        """
        super().__init__(kwargs)

        self_.first_number = first_number
        self_.last_number = last_number
        self_.next_number = next_number
        self_.number = number
        self_.prev_number = prev_number
        self_.size = size
        self_.total = total
        self_.type = type
