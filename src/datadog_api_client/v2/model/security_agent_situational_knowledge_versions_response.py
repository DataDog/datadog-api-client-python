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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_version_data import (
        SecurityAgentSituationalKnowledgeVersionData,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_versions_meta import (
        SecurityAgentSituationalKnowledgeVersionsMeta,
    )


class SecurityAgentSituationalKnowledgeVersionsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_version_data import (
            SecurityAgentSituationalKnowledgeVersionData,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_versions_meta import (
            SecurityAgentSituationalKnowledgeVersionsMeta,
        )

        return {
            "data": ([SecurityAgentSituationalKnowledgeVersionData],),
            "meta": (SecurityAgentSituationalKnowledgeVersionsMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[SecurityAgentSituationalKnowledgeVersionData],
        meta: SecurityAgentSituationalKnowledgeVersionsMeta,
        **kwargs,
    ):
        """
        Paginated list of situational knowledge versions.

        :param data: Version entries ordered newest first.
        :type data: [SecurityAgentSituationalKnowledgeVersionData]

        :param meta: Response metadata for listing situational knowledge versions.
        :type meta: SecurityAgentSituationalKnowledgeVersionsMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
