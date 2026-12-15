# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRuleValidationRequestType(ModelSimple):
    """
    The type of the request. The value is always `iac_custom_rule_validation_request`.

    :param value: If omitted defaults to "iac_custom_rule_validation_request". Must be one of ["iac_custom_rule_validation_request"].
    :type value: str
    """

    allowed_values = {
        "iac_custom_rule_validation_request",
    }
    IAC_CUSTOM_RULE_VALIDATION_REQUEST: ClassVar["SecurityIaCCustomRuleValidationRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRuleValidationRequestType.IAC_CUSTOM_RULE_VALIDATION_REQUEST = (
    SecurityIaCCustomRuleValidationRequestType("iac_custom_rule_validation_request")
)
