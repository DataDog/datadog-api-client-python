# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class TeamsHierarchyLinksResponseLinks(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "first": (str, none_type),
            "last": (str, none_type),
            "next": (str, none_type),
            "prev": (str, none_type),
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
        first: Union[str, none_type, UnsetType] = unset,
        last: Union[str, none_type, UnsetType] = unset,
        next: Union[str, none_type, UnsetType] = unset,
        prev: Union[str, none_type, UnsetType] = unset,
        self: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        When querying team hierarchy links, a set of links for navigation between different pages is included

        :param first: Link to the first page.
        :type first: str, none_type, optional

        :param last: Link to the last page.
        :type last: str, none_type, optional

        :param next: Link to the next page.
        :type next: str, none_type, optional

        :param prev: Link to the previous page.
        :type prev: str, none_type, optional

        :param self: Link to the current object.
        :type self: str, optional
        """
        if first is not unset:
            kwargs["first"] = first
        if last is not unset:
            kwargs["last"] = last
        if next is not unset:
            kwargs["next"] = next
        if prev is not unset:
            kwargs["prev"] = prev
        if self is not unset:
            kwargs["self"] = self
        super().__init__(kwargs)
