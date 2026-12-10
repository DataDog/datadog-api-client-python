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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_counts import (
        SecurityAgentSituationalKnowledgeCounts,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_meta import (
        SecurityAgentSituationalKnowledgeCountsMeta,
    )


class SecurityAgentSituationalKnowledgeCountsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_counts import (
            SecurityAgentSituationalKnowledgeCounts,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_meta import (
            SecurityAgentSituationalKnowledgeCountsMeta,
        )

        return {
            "data": (SecurityAgentSituationalKnowledgeCounts,),
            "meta": (SecurityAgentSituationalKnowledgeCountsMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: SecurityAgentSituationalKnowledgeCounts,
        meta: SecurityAgentSituationalKnowledgeCountsMeta,
        **kwargs,
    ):
        """
        Response with situational knowledge entry counts.

        :param data: Situational knowledge entry counts.
        :type data: SecurityAgentSituationalKnowledgeCounts

        :param meta: Metadata of situational knowledge entry counts.
        :type meta: SecurityAgentSituationalKnowledgeCountsMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
