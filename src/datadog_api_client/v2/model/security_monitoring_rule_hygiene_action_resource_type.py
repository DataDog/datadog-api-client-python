# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleHygieneActionResourceType(ModelSimple):
    """
    The rule hygiene action resource type. The value is always `rule_hygiene_action`.

    :param value: If omitted defaults to "rule_hygiene_action". Must be one of ["rule_hygiene_action"].
    :type value: str
    """

    allowed_values = {
        "rule_hygiene_action",
    }
    RULE_HYGIENE_ACTION: ClassVar["SecurityMonitoringRuleHygieneActionResourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleHygieneActionResourceType.RULE_HYGIENE_ACTION = SecurityMonitoringRuleHygieneActionResourceType(
    "rule_hygiene_action"
)
