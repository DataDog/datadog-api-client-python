# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringScheduledRuleExecutionsType(ModelSimple):
    """
    The scheduled rule executions resource type.

    :param value: If omitted defaults to "scheduled_rule_executions". Must be one of ["scheduled_rule_executions"].
    :type value: str
    """

    allowed_values = {
        "scheduled_rule_executions",
    }
    SCHEDULED_RULE_EXECUTIONS: ClassVar["SecurityMonitoringScheduledRuleExecutionsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringScheduledRuleExecutionsType.SCHEDULED_RULE_EXECUTIONS = SecurityMonitoringScheduledRuleExecutionsType(
    "scheduled_rule_executions"
)
