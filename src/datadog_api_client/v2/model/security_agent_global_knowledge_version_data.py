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
    from datadog_api_client.v2.model.security_agent_global_knowledge_version_attributes import (
        SecurityAgentGlobalKnowledgeVersionAttributes,
    )
    from datadog_api_client.v2.model.security_agent_global_knowledge_version_type import (
        SecurityAgentGlobalKnowledgeVersionType,
    )


class SecurityAgentGlobalKnowledgeVersionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_global_knowledge_version_attributes import (
            SecurityAgentGlobalKnowledgeVersionAttributes,
        )
        from datadog_api_client.v2.model.security_agent_global_knowledge_version_type import (
            SecurityAgentGlobalKnowledgeVersionType,
        )

        return {
            "attributes": (SecurityAgentGlobalKnowledgeVersionAttributes,),
            "id": (str,),
            "type": (SecurityAgentGlobalKnowledgeVersionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentGlobalKnowledgeVersionAttributes,
        id: str,
        type: SecurityAgentGlobalKnowledgeVersionType,
        **kwargs,
    ):
        """
        A single global knowledge version entry.

        :param attributes: Attributes of a single global knowledge version.
        :type attributes: SecurityAgentGlobalKnowledgeVersionAttributes

        :param id: Identifier for the version entry ( ``global:<version>`` ).
        :type id: str

        :param type: Resource type for a Bits Security Analyst global knowledge version.
        :type type: SecurityAgentGlobalKnowledgeVersionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
