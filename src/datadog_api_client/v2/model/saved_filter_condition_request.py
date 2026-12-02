# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.saved_filter_condition_operator import SavedFilterConditionOperator


class SavedFilterConditionRequest(ModelNormal):
    validations = {
        "attribute": {
            "min_length": 1,
        },
        "saved_filter_id": {},
        "value": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.saved_filter_condition_operator import SavedFilterConditionOperator

        return {
            "attribute": (str,),
            "operator": (SavedFilterConditionOperator,),
            "saved_filter_id": (str, none_type),
            "value": ([str],),
        }

    attribute_map = {
        "attribute": "attribute",
        "operator": "operator",
        "saved_filter_id": "saved_filter_id",
        "value": "value",
    }

    def __init__(
        self_,
        attribute: str,
        operator: SavedFilterConditionOperator,
        value: List[str],
        saved_filter_id: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        An inline condition to write in a saved filter. Nested saved-filter references are not supported.

        :param attribute: The attribute evaluated by the condition.
        :type attribute: str

        :param operator: The comparison operator used by a saved filter condition.
        :type operator: SavedFilterConditionOperator

        :param saved_filter_id: Nested saved-filter references are not supported. Omit this field or send null. All non-null values are rejected.
        :type saved_filter_id: str, none_type, optional

        :param value: Values used by the condition operator. Values must satisfy the selected operator and the organization targeting limits.
        :type value: [str]
        """
        if saved_filter_id is not unset:
            kwargs["saved_filter_id"] = saved_filter_id
        super().__init__(kwargs)

        self_.attribute = attribute
        self_.operator = operator
        self_.value = value
