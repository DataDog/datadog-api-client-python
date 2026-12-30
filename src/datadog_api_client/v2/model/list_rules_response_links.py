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


class ListRulesResponseLinks(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "next": (str,),
            "previous": (str,),
        }

    attribute_map = {
        "next": "next",
        "previous": "previous",
    }

    def __init__(self_, next: Union[str, UnsetType] = unset, previous: Union[str, UnsetType] = unset, **kwargs):
        """
        Links attributes.

        :param next: Link for the next set of rules.
        :type next: str, optional

        :param previous: Link for the previous set of rules. Omitted when the offset is lower than the page size.
        :type previous: str, optional
        """
        if next is not unset:
            kwargs["next"] = next
        if previous is not unset:
            kwargs["previous"] = previous
        super().__init__(kwargs)
