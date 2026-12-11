# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApplicationSecurityWafCustomRuleTagsCategory(ModelSimple):
    """
    The category of the WAF rule: `business_logic`, `attack_attempt`, `security_response`, or `api_security`.
        A `business_logic` rule cannot be blocking.

    :param value: Must be one of ["attack_attempt", "business_logic", "security_response", "api_security"].
    :type value: str
    """

    allowed_values = {
        "attack_attempt",
        "business_logic",
        "security_response",
        "api_security",
    }
    ATTACK_ATTEMPT: ClassVar["ApplicationSecurityWafCustomRuleTagsCategory"]
    BUSINESS_LOGIC: ClassVar["ApplicationSecurityWafCustomRuleTagsCategory"]
    SECURITY_RESPONSE: ClassVar["ApplicationSecurityWafCustomRuleTagsCategory"]
    API_SECURITY: ClassVar["ApplicationSecurityWafCustomRuleTagsCategory"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApplicationSecurityWafCustomRuleTagsCategory.ATTACK_ATTEMPT = ApplicationSecurityWafCustomRuleTagsCategory(
    "attack_attempt"
)
ApplicationSecurityWafCustomRuleTagsCategory.BUSINESS_LOGIC = ApplicationSecurityWafCustomRuleTagsCategory(
    "business_logic"
)
ApplicationSecurityWafCustomRuleTagsCategory.SECURITY_RESPONSE = ApplicationSecurityWafCustomRuleTagsCategory(
    "security_response"
)
ApplicationSecurityWafCustomRuleTagsCategory.API_SECURITY = ApplicationSecurityWafCustomRuleTagsCategory("api_security")
