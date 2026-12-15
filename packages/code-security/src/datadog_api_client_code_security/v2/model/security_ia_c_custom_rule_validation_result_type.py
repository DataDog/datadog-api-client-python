# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRuleValidationResultType(ModelSimple):
    """
    The type of the result. The value is always `iac_custom_rule_validation_result`.

    :param value: If omitted defaults to "iac_custom_rule_validation_result". Must be one of ["iac_custom_rule_validation_result"].
    :type value: str
    """

    allowed_values = {
        "iac_custom_rule_validation_result",
    }
    IAC_CUSTOM_RULE_VALIDATION_RESULT: ClassVar["SecurityIaCCustomRuleValidationResultType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRuleValidationResultType.IAC_CUSTOM_RULE_VALIDATION_RESULT = SecurityIaCCustomRuleValidationResultType(
    "iac_custom_rule_validation_result"
)
