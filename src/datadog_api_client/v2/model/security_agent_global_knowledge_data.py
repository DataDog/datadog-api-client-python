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
    from datadog_api_client.v2.model.security_agent_global_knowledge_attributes import (
        SecurityAgentGlobalKnowledgeAttributes,
    )
    from datadog_api_client.v2.model.security_agent_global_knowledge_type import SecurityAgentGlobalKnowledgeType


class SecurityAgentGlobalKnowledgeData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_global_knowledge_attributes import (
            SecurityAgentGlobalKnowledgeAttributes,
        )
        from datadog_api_client.v2.model.security_agent_global_knowledge_type import SecurityAgentGlobalKnowledgeType

        return {
            "attributes": (SecurityAgentGlobalKnowledgeAttributes,),
            "id": (str,),
            "type": (SecurityAgentGlobalKnowledgeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentGlobalKnowledgeAttributes,
        id: str,
        type: SecurityAgentGlobalKnowledgeType,
        **kwargs,
    ):
        """
        The global knowledge resource, shown as General Org Context in Datadog.

        :param attributes: Attributes of the global knowledge, shown as General Org Context in Datadog.
        :type attributes: SecurityAgentGlobalKnowledgeAttributes

        :param id: The organization ID.
        :type id: str

        :param type: Type of the global knowledge resource.
        :type type: SecurityAgentGlobalKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
