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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_result_data import (
        SecurityIaCCustomRuleValidationResultData,
    )


class SecurityIaCCustomRuleValidationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_result_data import (
            SecurityIaCCustomRuleValidationResultData,
        )

        return {
            "data": (SecurityIaCCustomRuleValidationResultData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityIaCCustomRuleValidationResultData, **kwargs):
        """
        The result of the validation of an IaC custom rule.

        :param data: The result of the validation.
        :type data: SecurityIaCCustomRuleValidationResultData
        """
        super().__init__(kwargs)

        self_.data = data
