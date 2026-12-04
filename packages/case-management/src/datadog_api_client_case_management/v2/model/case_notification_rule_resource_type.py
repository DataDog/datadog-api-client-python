# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CaseNotificationRuleResourceType(ModelSimple):
    """
    Notification rule resource type

    :param value: If omitted defaults to "notification_rule". Must be one of ["notification_rule"].
    :type value: str
    """

    allowed_values = {
        "notification_rule",
    }
    NOTIFICATION_RULE: ClassVar["CaseNotificationRuleResourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CaseNotificationRuleResourceType.NOTIFICATION_RULE = CaseNotificationRuleResourceType("notification_rule")
