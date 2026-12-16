# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorNotificationRuleDynamicRecipientsType(ModelSimple):
    """
    How owners are resolved: `team` routes to the teams in the alert's `team` tag,
        and `service` routes to the owners of the service in the alert's `service` tag.

    :param value: Must be one of ["team", "service"].
    :type value: str
    """

    allowed_values = {
        "team",
        "service",
    }
    TEAM: ClassVar["MonitorNotificationRuleDynamicRecipientsType"]
    SERVICE: ClassVar["MonitorNotificationRuleDynamicRecipientsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorNotificationRuleDynamicRecipientsType.TEAM = MonitorNotificationRuleDynamicRecipientsType("team")
MonitorNotificationRuleDynamicRecipientsType.SERVICE = MonitorNotificationRuleDynamicRecipientsType("service")
