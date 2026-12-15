# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_attributes import (
        SecurityIaCCustomRuleAttributes,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_type import SecurityIaCCustomRuleType


class SecurityIaCCustomRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_attributes import (
            SecurityIaCCustomRuleAttributes,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_type import SecurityIaCCustomRuleType

        return {
            "attributes": (SecurityIaCCustomRuleAttributes,),
            "id": (str,),
            "type": (SecurityIaCCustomRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: SecurityIaCCustomRuleAttributes, id: str, type: SecurityIaCCustomRuleType, **kwargs
    ):
        """
        An IaC custom rule and its current revision.

        :param attributes: The attributes of an IaC custom rule, from its current revision.
        :type attributes: SecurityIaCCustomRuleAttributes

        :param id: The ID of the rule, for example ``custom-terraform-aws-s3-bucket-without-encryption``.
        :type id: str

        :param type: The type of the resource. The value is always ``iac_custom_rules``.
        :type type: SecurityIaCCustomRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
