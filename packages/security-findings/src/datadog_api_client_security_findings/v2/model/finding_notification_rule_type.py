# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FindingNotificationRuleType(ModelSimple):
    """
    The JSON:API type for notification rules. It is shared with the notification rules endpoints at `/api/v2/security/vulnerabilities/notification_rules`, which read and write the same notification rules as this API.

    :param value: If omitted defaults to "notification_rules". Must be one of ["notification_rules"].
    :type value: str
    """

    allowed_values = {
        "notification_rules",
    }
    NOTIFICATION_RULES: ClassVar["FindingNotificationRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FindingNotificationRuleType.NOTIFICATION_RULES = FindingNotificationRuleType("notification_rules")
