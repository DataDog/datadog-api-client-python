# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityIaCCustomRuleRevisionType(ModelSimple):
    """
    The type of the resource. The value is always `iac_custom_rule_revisions`.

    :param value: If omitted defaults to "iac_custom_rule_revisions". Must be one of ["iac_custom_rule_revisions"].
    :type value: str
    """

    allowed_values = {
        "iac_custom_rule_revisions",
    }
    IAC_CUSTOM_RULE_REVISIONS: ClassVar["SecurityIaCCustomRuleRevisionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityIaCCustomRuleRevisionType.IAC_CUSTOM_RULE_REVISIONS = SecurityIaCCustomRuleRevisionType(
    "iac_custom_rule_revisions"
)
