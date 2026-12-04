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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_create_attributes import (
        SecurityIaCCustomRuleCreateAttributes,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_type import SecurityIaCCustomRuleType


class SecurityIaCCustomRuleCreateData(ModelNormal):
    validations = {
        "id": {
            "max_length": 128,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_create_attributes import (
            SecurityIaCCustomRuleCreateAttributes,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_type import SecurityIaCCustomRuleType

        return {
            "attributes": (SecurityIaCCustomRuleCreateAttributes,),
            "id": (str,),
            "type": (SecurityIaCCustomRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityIaCCustomRuleCreateAttributes,
        type: SecurityIaCCustomRuleType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The IaC custom rule to create.

        :param attributes: The attributes of the IaC custom rule to create.
        :type attributes: SecurityIaCCustomRuleCreateAttributes

        :param id: The ID of the rule: ``custom-`` followed by lowercase letters, digits, and single hyphens,
            at most 128 characters.
            When you omit it, the API builds ``custom-{platform}-{provider}-{name}`` from the attributes.
        :type id: str, optional

        :param type: The type of the resource. The value is always ``iac_custom_rules``.
        :type type: SecurityIaCCustomRuleType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
