# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentDetectionRuleType(ModelSimple):
    """
    The type of the resource. Always `security_agent_detection_rule`.

    :param value: If omitted defaults to "security_agent_detection_rule". Must be one of ["security_agent_detection_rule"].
    :type value: str
    """

    allowed_values = {
        "security_agent_detection_rule",
    }
    SECURITY_AGENT_DETECTION_RULE: ClassVar["SecurityAgentDetectionRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentDetectionRuleType.SECURITY_AGENT_DETECTION_RULE = SecurityAgentDetectionRuleType(
    "security_agent_detection_rule"
)
