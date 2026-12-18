# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.llm_obs_custom_pricing_model_match_clause import (
        LLMObsCustomPricingModelMatchClause,
    )


class LLMObsCustomPricingModelMatch(ModelNormal):
    validations = {
        "_or": {
            "min_items": 1,
        },
    }
    _nullable = True

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_model_match_clause import (
            LLMObsCustomPricingModelMatchClause,
        )

        return {
            "contains": (str,),
            "ends_with": (str,),
            "equals": (str,),
            "_or": ([LLMObsCustomPricingModelMatchClause],),
            "starts_with": (str,),
        }

    attribute_map = {
        "contains": "contains",
        "ends_with": "ends_with",
        "equals": "equals",
        "_or": "or",
        "starts_with": "starts_with",
    }

    def __init__(
        self_,
        contains: Union[str, UnsetType] = unset,
        ends_with: Union[str, UnsetType] = unset,
        equals: Union[str, UnsetType] = unset,
        _or: Union[List[LLMObsCustomPricingModelMatchClause], UnsetType] = unset,
        starts_with: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Additional model names that a ``custom_model`` rule applies to. Set exactly one key:
        ``equals`` , ``starts_with`` , ``ends_with`` , or ``contains`` with a non-empty string, or ``or``
        with a flat list of those conditions. Regular expressions, ``and`` , and nested ``or``
        are not supported. The compact JSON must be at most 1 KiB.
        Only allowed on ``custom_model`` rules.

        :param contains: Matches model names that contain this string.
        :type contains: str, optional

        :param ends_with: Matches model names that end with this string.
        :type ends_with: str, optional

        :param equals: Matches model names equal to this string.
        :type equals: str, optional

        :param _or: A list of model name conditions, any one of which matches.
        :type _or: [LLMObsCustomPricingModelMatchClause], optional

        :param starts_with: Matches model names that start with this string.
        :type starts_with: str, optional
        """
        if contains is not unset:
            kwargs["contains"] = contains
        if ends_with is not unset:
            kwargs["ends_with"] = ends_with
        if equals is not unset:
            kwargs["equals"] = equals
        if _or is not unset:
            kwargs["_or"] = _or
        if starts_with is not unset:
            kwargs["starts_with"] = starts_with
        super().__init__(kwargs)
