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
    from datadog_api_client.v2.model.security_agent_global_knowledge_version_data import (
        SecurityAgentGlobalKnowledgeVersionData,
    )
    from datadog_api_client.v2.model.security_agent_global_knowledge_versions_meta import (
        SecurityAgentGlobalKnowledgeVersionsMeta,
    )


class SecurityAgentGlobalKnowledgeVersionsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_global_knowledge_version_data import (
            SecurityAgentGlobalKnowledgeVersionData,
        )
        from datadog_api_client.v2.model.security_agent_global_knowledge_versions_meta import (
            SecurityAgentGlobalKnowledgeVersionsMeta,
        )

        return {
            "data": ([SecurityAgentGlobalKnowledgeVersionData],),
            "meta": (SecurityAgentGlobalKnowledgeVersionsMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[SecurityAgentGlobalKnowledgeVersionData],
        meta: SecurityAgentGlobalKnowledgeVersionsMeta,
        **kwargs,
    ):
        """
        Paginated list of global knowledge versions.

        :param data: List of global knowledge version entries ordered newest first.
        :type data: [SecurityAgentGlobalKnowledgeVersionData]

        :param meta: Response metadata for listing global knowledge versions.
        :type meta: SecurityAgentGlobalKnowledgeVersionsMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
