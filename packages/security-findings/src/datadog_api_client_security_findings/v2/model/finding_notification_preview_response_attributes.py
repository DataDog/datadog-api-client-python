# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.finding_notification_preview_result import (
        FindingNotificationPreviewResult,
    )


class FindingNotificationPreviewResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_preview_result import (
            FindingNotificationPreviewResult,
        )

        return {
            "preview_results": ([FindingNotificationPreviewResult],),
        }

    attribute_map = {
        "preview_results": "preview_results",
    }

    def __init__(self_, preview_results: List[FindingNotificationPreviewResult], **kwargs):
        """
        The attributes of the notification preview response.

        :param preview_results: The preview results, one per finding type in the rule.
        :type preview_results: [FindingNotificationPreviewResult]
        """
        super().__init__(kwargs)

        self_.preview_results = preview_results
