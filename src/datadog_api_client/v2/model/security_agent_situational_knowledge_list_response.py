# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_situational_knowledge_data import (
        SecurityAgentSituationalKnowledgeData,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_list_meta import (
        SecurityAgentSituationalKnowledgeListMeta,
    )


class SecurityAgentSituationalKnowledgeListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_data import (
            SecurityAgentSituationalKnowledgeData,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_list_meta import (
            SecurityAgentSituationalKnowledgeListMeta,
        )

        return {
            "data": ([SecurityAgentSituationalKnowledgeData],),
            "meta": (SecurityAgentSituationalKnowledgeListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[SecurityAgentSituationalKnowledgeData],
        meta: SecurityAgentSituationalKnowledgeListMeta,
        **kwargs,
    ):
        """
        Paginated list of situational knowledge entries.

        :param data: Situational knowledge entries for the requested page.
        :type data: [SecurityAgentSituationalKnowledgeData]

        :param meta: Response metadata for listing situational knowledge entries.
        :type meta: SecurityAgentSituationalKnowledgeListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
