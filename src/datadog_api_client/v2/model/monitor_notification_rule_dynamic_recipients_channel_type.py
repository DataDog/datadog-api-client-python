# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorNotificationRuleDynamicRecipientsChannelType(ModelSimple):
    """
    A notification channel type that dynamic recipients can route to.

    :param value: Must be one of ["slack", "email", "microsoft-teams", "pagerduty", "servicenow", "oncall"].
    :type value: str
    """

    allowed_values = {
        "slack",
        "email",
        "microsoft-teams",
        "pagerduty",
        "servicenow",
        "oncall",
    }
    SLACK: ClassVar["MonitorNotificationRuleDynamicRecipientsChannelType"]
    EMAIL: ClassVar["MonitorNotificationRuleDynamicRecipientsChannelType"]
    MICROSOFT_TEAMS: ClassVar["MonitorNotificationRuleDynamicRecipientsChannelType"]
    PAGERDUTY: ClassVar["MonitorNotificationRuleDynamicRecipientsChannelType"]
    SERVICENOW: ClassVar["MonitorNotificationRuleDynamicRecipientsChannelType"]
    ONCALL: ClassVar["MonitorNotificationRuleDynamicRecipientsChannelType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorNotificationRuleDynamicRecipientsChannelType.SLACK = MonitorNotificationRuleDynamicRecipientsChannelType("slack")
MonitorNotificationRuleDynamicRecipientsChannelType.EMAIL = MonitorNotificationRuleDynamicRecipientsChannelType("email")
MonitorNotificationRuleDynamicRecipientsChannelType.MICROSOFT_TEAMS = (
    MonitorNotificationRuleDynamicRecipientsChannelType("microsoft-teams")
)
MonitorNotificationRuleDynamicRecipientsChannelType.PAGERDUTY = MonitorNotificationRuleDynamicRecipientsChannelType(
    "pagerduty"
)
MonitorNotificationRuleDynamicRecipientsChannelType.SERVICENOW = MonitorNotificationRuleDynamicRecipientsChannelType(
    "servicenow"
)
MonitorNotificationRuleDynamicRecipientsChannelType.ONCALL = MonitorNotificationRuleDynamicRecipientsChannelType(
    "oncall"
)
