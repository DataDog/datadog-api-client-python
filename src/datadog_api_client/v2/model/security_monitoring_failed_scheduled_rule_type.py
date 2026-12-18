# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringFailedScheduledRuleType(ModelSimple):
    """
    The failing scheduled rule resource type.

    :param value: If omitted defaults to "failed_scheduled_rule". Must be one of ["failed_scheduled_rule"].
    :type value: str
    """

    allowed_values = {
        "failed_scheduled_rule",
    }
    FAILED_SCHEDULED_RULE: ClassVar["SecurityMonitoringFailedScheduledRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringFailedScheduledRuleType.FAILED_SCHEDULED_RULE = SecurityMonitoringFailedScheduledRuleType(
    "failed_scheduled_rule"
)
