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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_versions_meta_page import (
        SecurityAgentSituationalKnowledgeVersionsMetaPage,
    )


class SecurityAgentSituationalKnowledgeVersionsMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_versions_meta_page import (
            SecurityAgentSituationalKnowledgeVersionsMetaPage,
        )

        return {
            "page": (SecurityAgentSituationalKnowledgeVersionsMetaPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: SecurityAgentSituationalKnowledgeVersionsMetaPage, **kwargs):
        """
        Response metadata for listing situational knowledge versions.

        :param page: Pagination metadata for situational knowledge versions.
        :type page: SecurityAgentSituationalKnowledgeVersionsMetaPage
        """
        super().__init__(kwargs)

        self_.page = page
