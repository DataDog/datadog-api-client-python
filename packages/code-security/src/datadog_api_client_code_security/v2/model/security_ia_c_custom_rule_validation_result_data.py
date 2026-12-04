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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_result_attributes import (
        SecurityIaCCustomRuleValidationResultAttributes,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_result_type import (
        SecurityIaCCustomRuleValidationResultType,
    )


class SecurityIaCCustomRuleValidationResultData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_result_attributes import (
            SecurityIaCCustomRuleValidationResultAttributes,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_result_type import (
            SecurityIaCCustomRuleValidationResultType,
        )

        return {
            "attributes": (SecurityIaCCustomRuleValidationResultAttributes,),
            "id": (str,),
            "type": (SecurityIaCCustomRuleValidationResultType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityIaCCustomRuleValidationResultAttributes,
        id: str,
        type: SecurityIaCCustomRuleValidationResultType,
        **kwargs,
    ):
        """
        The result of the validation.

        :param attributes: The outcome of the validation.
        :type attributes: SecurityIaCCustomRuleValidationResultAttributes

        :param id: The ID of this validation result, a random UUID (universally unique identifier).
        :type id: str

        :param type: The type of the result. The value is always ``iac_custom_rule_validation_result``.
        :type type: SecurityIaCCustomRuleValidationResultType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
