# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.custom_rule_request_data_attributes import (
        CustomRuleRequestDataAttributes,
    )
    from datadog_api_client_code_security.v2.model.custom_rule_data_type import CustomRuleDataType


class CustomRuleRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.custom_rule_request_data_attributes import (
            CustomRuleRequestDataAttributes,
        )
        from datadog_api_client_code_security.v2.model.custom_rule_data_type import CustomRuleDataType

        return {
            "attributes": (CustomRuleRequestDataAttributes,),
            "id": (str,),
            "type": (CustomRuleDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[CustomRuleRequestDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[CustomRuleDataType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data object for a custom rule create or update request.

        :param attributes: Attributes for creating or updating a custom rule.
        :type attributes: CustomRuleRequestDataAttributes, optional

        :param id: Rule identifier
        :type id: str, optional

        :param type: Resource type
        :type type: CustomRuleDataType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
