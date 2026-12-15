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
    from datadog_api_client_security_findings.v2.model.preview_finding_notification_rule_attributes import (
        PreviewFindingNotificationRuleAttributes,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_type import FindingNotificationRuleType


class PreviewFindingNotificationRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.preview_finding_notification_rule_attributes import (
            PreviewFindingNotificationRuleAttributes,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_type import (
            FindingNotificationRuleType,
        )

        return {
            "attributes": (PreviewFindingNotificationRuleAttributes,),
            "type": (FindingNotificationRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: PreviewFindingNotificationRuleAttributes, type: FindingNotificationRuleType, **kwargs
    ):
        """
        The data of the notification rule preview request.

        :param attributes: The attributes of the notification rule preview request.
        :type attributes: PreviewFindingNotificationRuleAttributes

        :param type: The JSON:API type for notification rules. It is shared with the notification rules endpoints at ``/api/v2/security/vulnerabilities/notification_rules`` , which read and write the same notification rules as this API.
        :type type: FindingNotificationRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
