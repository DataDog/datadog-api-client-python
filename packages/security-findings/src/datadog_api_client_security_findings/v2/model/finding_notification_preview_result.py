# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_finding_type import (
        FindingNotificationRuleFindingType,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_preview_status import (
        FindingNotificationPreviewStatus,
    )


class FindingNotificationPreviewResult(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_finding_type import (
            FindingNotificationRuleFindingType,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_preview_status import (
            FindingNotificationPreviewStatus,
        )

        return {
            "finding_type": (FindingNotificationRuleFindingType,),
            "notification_status": (FindingNotificationPreviewStatus,),
        }

    attribute_map = {
        "finding_type": "finding_type",
        "notification_status": "notification_status",
    }

    def __init__(
        self_,
        finding_type: FindingNotificationRuleFindingType,
        notification_status: FindingNotificationPreviewStatus,
        **kwargs,
    ):
        """
        The preview result for a single finding type.

        :param finding_type: The type of security finding that the notification rule applies to.
        :type finding_type: FindingNotificationRuleFindingType

        :param notification_status: The notification status for the given finding type. ``success`` means a matching finding was found and the test notification was queued. ``default`` means no matching finding was found and a placeholder test notification was queued instead. ``error`` means the test notification couldn't be built or queued. A queued notification can still fail to reach its target later; the response doesn't report it.
        :type notification_status: FindingNotificationPreviewStatus
        """
        super().__init__(kwargs)

        self_.finding_type = finding_type
        self_.notification_status = notification_status
