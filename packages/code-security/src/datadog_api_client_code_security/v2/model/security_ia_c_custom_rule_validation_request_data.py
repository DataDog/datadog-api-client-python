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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_request_attributes import (
        SecurityIaCCustomRuleValidationRequestAttributes,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_request_type import (
        SecurityIaCCustomRuleValidationRequestType,
    )


class SecurityIaCCustomRuleValidationRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_request_attributes import (
            SecurityIaCCustomRuleValidationRequestAttributes,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_request_type import (
            SecurityIaCCustomRuleValidationRequestType,
        )

        return {
            "attributes": (SecurityIaCCustomRuleValidationRequestAttributes,),
            "type": (SecurityIaCCustomRuleValidationRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityIaCCustomRuleValidationRequestAttributes,
        type: SecurityIaCCustomRuleValidationRequestType,
        **kwargs,
    ):
        """
        The rule to validate.

        :param attributes: The rule to validate.
        :type attributes: SecurityIaCCustomRuleValidationRequestAttributes

        :param type: The type of the request. The value is always ``iac_custom_rule_validation_request``.
        :type type: SecurityIaCCustomRuleValidationRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
