# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class ConfigurationPolicyViolationGroupsResponseMetaPage(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "first_number": (int,),
            "last_number": (int, none_type),
            "next_number": (int, none_type),
            "number": (int,),
            "prev_number": (int, none_type),
            "size": (int,),
            "total": (int, none_type),
            "type": (str,),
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
        first_number: Union[int, UnsetType] = unset,
        last_number: Union[int, none_type, UnsetType] = unset,
        next_number: Union[int, none_type, UnsetType] = unset,
        number: Union[int, UnsetType] = unset,
        prev_number: Union[int, none_type, UnsetType] = unset,
        size: Union[int, UnsetType] = unset,
        total: Union[int, none_type, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Pagination details.

        :param first_number: The first page number.
        :type first_number: int, optional

        :param last_number: The last page number.
        :type last_number: int, none_type, optional

        :param next_number: The next page number.
        :type next_number: int, none_type, optional

        :param number: The current page number.
        :type number: int, optional

        :param prev_number: The previous page number.
        :type prev_number: int, none_type, optional

        :param size: The page size.
        :type size: int, optional

        :param total: The total number of groups.
        :type total: int, none_type, optional

        :param type: The pagination type.
        :type type: str, optional
        """
        if first_number is not unset:
            kwargs["first_number"] = first_number
        if last_number is not unset:
            kwargs["last_number"] = last_number
        if next_number is not unset:
            kwargs["next_number"] = next_number
        if number is not unset:
            kwargs["number"] = number
        if prev_number is not unset:
            kwargs["prev_number"] = prev_number
        if size is not unset:
            kwargs["size"] = size
        if total is not unset:
            kwargs["total"] = total
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
