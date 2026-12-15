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
    from datadog_api_client_security_findings.v2.model.finding_notification_rule import FindingNotificationRule
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_links import (
        FindingNotificationRuleListLinks,
    )
    from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_meta import (
        FindingNotificationRuleListMeta,
    )


class FindingNotificationRuleListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.finding_notification_rule import FindingNotificationRule
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_links import (
            FindingNotificationRuleListLinks,
        )
        from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_meta import (
            FindingNotificationRuleListMeta,
        )

        return {
            "data": ([FindingNotificationRule],),
            "links": (FindingNotificationRuleListLinks,),
            "meta": (FindingNotificationRuleListMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[FindingNotificationRule],
        links: FindingNotificationRuleListLinks,
        meta: FindingNotificationRuleListMeta,
        **kwargs,
    ):
        """
        The list of notification rules, with pagination metadata.

        :param data: The list of notification rules.
        :type data: [FindingNotificationRule]

        :param links: Pagination links for the list of notification rules.
        :type links: FindingNotificationRuleListLinks

        :param meta: Metadata for the list of notification rules.
        :type meta: FindingNotificationRuleListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
