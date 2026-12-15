# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityMonitoringRuleTypeRead(ModelSimple):
    """
    The rule type.

    :param value: Must be one of ["log_detection", "infrastructure_configuration", "workload_security", "cloud_configuration", "application_security", "api_security", "workload_activity", "workload_hardening"].
    :type value: str
    """

    allowed_values = {
        "log_detection",
        "infrastructure_configuration",
        "workload_security",
        "cloud_configuration",
        "application_security",
        "api_security",
        "workload_activity",
        "workload_hardening",
    }
    LOG_DETECTION: ClassVar["SecurityMonitoringRuleTypeRead"]
    INFRASTRUCTURE_CONFIGURATION: ClassVar["SecurityMonitoringRuleTypeRead"]
    WORKLOAD_SECURITY: ClassVar["SecurityMonitoringRuleTypeRead"]
    CLOUD_CONFIGURATION: ClassVar["SecurityMonitoringRuleTypeRead"]
    APPLICATION_SECURITY: ClassVar["SecurityMonitoringRuleTypeRead"]
    API_SECURITY: ClassVar["SecurityMonitoringRuleTypeRead"]
    WORKLOAD_ACTIVITY: ClassVar["SecurityMonitoringRuleTypeRead"]
    WORKLOAD_HARDENING: ClassVar["SecurityMonitoringRuleTypeRead"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityMonitoringRuleTypeRead.LOG_DETECTION = SecurityMonitoringRuleTypeRead("log_detection")
SecurityMonitoringRuleTypeRead.INFRASTRUCTURE_CONFIGURATION = SecurityMonitoringRuleTypeRead(
    "infrastructure_configuration"
)
SecurityMonitoringRuleTypeRead.WORKLOAD_SECURITY = SecurityMonitoringRuleTypeRead("workload_security")
SecurityMonitoringRuleTypeRead.CLOUD_CONFIGURATION = SecurityMonitoringRuleTypeRead("cloud_configuration")
SecurityMonitoringRuleTypeRead.APPLICATION_SECURITY = SecurityMonitoringRuleTypeRead("application_security")
SecurityMonitoringRuleTypeRead.API_SECURITY = SecurityMonitoringRuleTypeRead("api_security")
SecurityMonitoringRuleTypeRead.WORKLOAD_ACTIVITY = SecurityMonitoringRuleTypeRead("workload_activity")
SecurityMonitoringRuleTypeRead.WORKLOAD_HARDENING = SecurityMonitoringRuleTypeRead("workload_hardening")
