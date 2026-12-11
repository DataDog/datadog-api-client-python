# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FindingNotificationRuleRoutingMode(ModelSimple):
    """
    The routing mode for the notification rule: `manual` sends notifications to the configured targets, `dynamic` sends them to the team attached to the finding.

    :param value: Must be one of ["manual", "dynamic"].
    :type value: str
    """

    allowed_values = {
        "manual",
        "dynamic",
    }
    MANUAL: ClassVar["FindingNotificationRuleRoutingMode"]
    DYNAMIC: ClassVar["FindingNotificationRuleRoutingMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FindingNotificationRuleRoutingMode.MANUAL = FindingNotificationRuleRoutingMode("manual")
FindingNotificationRuleRoutingMode.DYNAMIC = FindingNotificationRuleRoutingMode("dynamic")
