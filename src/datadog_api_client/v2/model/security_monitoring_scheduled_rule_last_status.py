# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringScheduledRuleLastStatus(ModelSimple):
    """
    The most recent completed execution's status on the current compatible version. Null if no execution is recorded for that version.

    :param value: Must be one of ["success", "failed"].
    :type value: str
    """

    allowed_values = {
        "success",
        "failed",
    }
    SUCCESS: ClassVar["SecurityMonitoringScheduledRuleLastStatus"]
    FAILED: ClassVar["SecurityMonitoringScheduledRuleLastStatus"]

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringScheduledRuleLastStatus.SUCCESS = SecurityMonitoringScheduledRuleLastStatus("success")
SecurityMonitoringScheduledRuleLastStatus.FAILED = SecurityMonitoringScheduledRuleLastStatus("failed")
