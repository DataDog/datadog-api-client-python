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
    from datadog_api_client_code_security.v2.model.secret_rule_data_attributes import SecretRuleDataAttributes
    from datadog_api_client_code_security.v2.model.secret_rule_data_type import SecretRuleDataType


class SecretRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.secret_rule_data_attributes import SecretRuleDataAttributes
        from datadog_api_client_code_security.v2.model.secret_rule_data_type import SecretRuleDataType

        return {
            "attributes": (SecretRuleDataAttributes,),
            "id": (str,),
            "type": (SecretRuleDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: SecretRuleDataType,
        attributes: Union[SecretRuleDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object representing a secret detection rule, including its attributes and resource type.

        :param attributes: The attributes of a secret detection rule, including its pattern, priority, and validation configuration.
        :type attributes: SecretRuleDataAttributes, optional

        :param id: The unique identifier of the secret rule resource.
        :type id: str, optional

        :param type: Secret rule resource type.
        :type type: SecretRuleDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
