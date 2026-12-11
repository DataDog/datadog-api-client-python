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
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_page_info import (
        FindingNotificationRuleListPageInfo,
    )


class FindingNotificationRuleListMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_page_info import (
            FindingNotificationRuleListPageInfo,
        )

        return {
            "page": (FindingNotificationRuleListPageInfo,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: FindingNotificationRuleListPageInfo, **kwargs):
        """
        Metadata for the list of notification rules.

        :param page: Pagination information for the list of notification rules.
        :type page: FindingNotificationRuleListPageInfo
        """
        super().__init__(kwargs)

        self_.page = page
