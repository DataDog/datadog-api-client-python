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


class LLMObsCustomPricingModelMatchClause(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "contains": (str,),
            "ends_with": (str,),
            "equals": (str,),
            "starts_with": (str,),
        }

    attribute_map = {
        "contains": "contains",
        "ends_with": "ends_with",
        "equals": "equals",
        "starts_with": "starts_with",
    }

    def __init__(
        self_,
        contains: Union[str, UnsetType] = unset,
        ends_with: Union[str, UnsetType] = unset,
        equals: Union[str, UnsetType] = unset,
        starts_with: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A single model name condition. Set exactly one of ``equals`` , ``starts_with`` , ``ends_with`` ,
        or ``contains`` to a non-empty string.

        :param contains: Matches model names that contain this string.
        :type contains: str, optional

        :param ends_with: Matches model names that end with this string.
        :type ends_with: str, optional

        :param equals: Matches model names equal to this string.
        :type equals: str, optional

        :param starts_with: Matches model names that start with this string.
        :type starts_with: str, optional
        """
        if contains is not unset:
            kwargs["contains"] = contains
        if ends_with is not unset:
            kwargs["ends_with"] = ends_with
        if equals is not unset:
            kwargs["equals"] = equals
        if starts_with is not unset:
            kwargs["starts_with"] = starts_with
        super().__init__(kwargs)
