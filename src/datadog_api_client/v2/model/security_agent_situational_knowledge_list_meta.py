# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_by_status import (
        SecurityAgentSituationalKnowledgeCountsByStatus,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_list_meta_page import (
        SecurityAgentSituationalKnowledgeListMetaPage,
    )


class SecurityAgentSituationalKnowledgeListMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_by_status import (
            SecurityAgentSituationalKnowledgeCountsByStatus,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_list_meta_page import (
            SecurityAgentSituationalKnowledgeListMetaPage,
        )

        return {
            "counts_by_status": (SecurityAgentSituationalKnowledgeCountsByStatus,),
            "page": (SecurityAgentSituationalKnowledgeListMetaPage,),
        }

    attribute_map = {
        "counts_by_status": "counts_by_status",
        "page": "page",
    }

    def __init__(
        self_,
        counts_by_status: SecurityAgentSituationalKnowledgeCountsByStatus,
        page: SecurityAgentSituationalKnowledgeListMetaPage,
        **kwargs,
    ):
        """
        Response metadata for listing situational knowledge entries.

        :param counts_by_status: Counts of non-deleted situational knowledge entries grouped by status.
        :type counts_by_status: SecurityAgentSituationalKnowledgeCountsByStatus

        :param page: Pagination metadata for situational knowledge listing.
        :type page: SecurityAgentSituationalKnowledgeListMetaPage
        """
        super().__init__(kwargs)

        self_.counts_by_status = counts_by_status
        self_.page = page
