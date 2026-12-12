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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_data import (
        SecurityAgentProceduralKnowledgeData,
    )
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_list_meta import (
        SecurityAgentProceduralKnowledgeListMeta,
    )


class SecurityAgentProceduralKnowledgeListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_data import (
            SecurityAgentProceduralKnowledgeData,
        )
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_list_meta import (
            SecurityAgentProceduralKnowledgeListMeta,
        )

        return {
            "data": ([SecurityAgentProceduralKnowledgeData],),
            "meta": (SecurityAgentProceduralKnowledgeListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[SecurityAgentProceduralKnowledgeData],
        meta: SecurityAgentProceduralKnowledgeListMeta,
        **kwargs,
    ):
        """
        Response containing one page of procedural knowledge.

        :param data: The procedures on this page.
        :type data: [SecurityAgentProceduralKnowledgeData]

        :param meta: Metadata of a procedural knowledge list.
        :type meta: SecurityAgentProceduralKnowledgeListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
