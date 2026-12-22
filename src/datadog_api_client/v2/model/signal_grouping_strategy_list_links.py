# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class SignalGroupingStrategyListLinks(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "first": (str,),
            "last": (str,),
            "next": (str,),
            "prev": (str,),
            "self": (str,),
        }

    attribute_map = {
        "first": "first",
        "last": "last",
        "next": "next",
        "prev": "prev",
        "self": "self",
    }

    def __init__(
        self_,
        first: str,
        self: str,
        last: Union[str, UnsetType] = unset,
        next: Union[str, UnsetType] = unset,
        prev: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Pagination links for a strategy list.

        :param first: The first page URL.
        :type first: str

        :param last: The last page URL.
        :type last: str, optional

        :param next: The next page URL.
        :type next: str, optional

        :param prev: The previous page URL.
        :type prev: str, optional

        :param self: The current page URL.
        :type self: str
        """
        if last is not unset:
            kwargs["last"] = last
        if next is not unset:
            kwargs["next"] = next
        if prev is not unset:
            kwargs["prev"] = prev
        super().__init__(kwargs)

        self_.first = first
        self_.self = self
