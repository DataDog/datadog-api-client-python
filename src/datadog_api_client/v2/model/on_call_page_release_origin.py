# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class OnCallPageReleaseOrigin(ModelSimple):
    """
    Why the Page has a scheduled release or re-trigger. Read together with `release_at`.
        Set with `release_at` while a support-hours hold, manual snooze, or acknowledgment re-trigger timer
        is active in the Page state. Both fields are omitted when none of these states is active.

        - `team_rules_active_hours`: Execution of the routing rule's policy is held until the next
          support-hours window unless a user releases it earlier. Other routing actions can run immediately.
        - `manual_snooze`: A user snoozed the Page.
        - `ack_timeout`: An acknowledgment timeout re-triggers the Page. This value does not indicate an
          initial support-hours hold or confirm notification delivery.

    :param value: Must be one of ["ack_timeout", "team_rules_active_hours", "manual_snooze"].
    :type value: str
    """

    allowed_values = {
        "ack_timeout",
        "team_rules_active_hours",
        "manual_snooze",
    }
    ACK_TIMEOUT: ClassVar["OnCallPageReleaseOrigin"]
    TEAM_RULES_ACTIVE_HOURS: ClassVar["OnCallPageReleaseOrigin"]
    MANUAL_SNOOZE: ClassVar["OnCallPageReleaseOrigin"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


OnCallPageReleaseOrigin.ACK_TIMEOUT = OnCallPageReleaseOrigin("ack_timeout")
OnCallPageReleaseOrigin.TEAM_RULES_ACTIVE_HOURS = OnCallPageReleaseOrigin("team_rules_active_hours")
OnCallPageReleaseOrigin.MANUAL_SNOOZE = OnCallPageReleaseOrigin("manual_snooze")
