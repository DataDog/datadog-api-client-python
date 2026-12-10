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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_count import (
        SecurityAgentSituationalKnowledgeCount,
    )


class SecurityAgentSituationalKnowledgeCountsAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_count import (
            SecurityAgentSituationalKnowledgeCount,
        )

        return {
            "entries": ([SecurityAgentSituationalKnowledgeCount],),
            "org_id": (int,),
        }

    attribute_map = {
        "entries": "entries",
        "org_id": "org_id",
    }

    def __init__(self_, entries: List[SecurityAgentSituationalKnowledgeCount], org_id: int, **kwargs):
        """
        Attributes of situational knowledge entry counts.

        :param entries: One count per group, largest first.
        :type entries: [SecurityAgentSituationalKnowledgeCount]

        :param org_id: The organization ID.
        :type org_id: int
        """
        super().__init__(kwargs)

        self_.entries = entries
        self_.org_id = org_id
