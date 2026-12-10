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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_list_attributes import (
        SecurityAgentProceduralKnowledgeListAttributes,
    )
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_list_type import (
        SecurityAgentProceduralKnowledgeListType,
    )


class SecurityAgentProceduralKnowledgeList(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_list_attributes import (
            SecurityAgentProceduralKnowledgeListAttributes,
        )
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_list_type import (
            SecurityAgentProceduralKnowledgeListType,
        )

        return {
            "attributes": (SecurityAgentProceduralKnowledgeListAttributes,),
            "id": (str,),
            "type": (SecurityAgentProceduralKnowledgeListType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentProceduralKnowledgeListAttributes,
        id: str,
        type: SecurityAgentProceduralKnowledgeListType,
        **kwargs,
    ):
        """
        The organization's procedures.

        :param attributes: Attributes of the organization's procedures.
        :type attributes: SecurityAgentProceduralKnowledgeListAttributes

        :param id: The organization ID.
        :type id: str

        :param type: Type of the procedural knowledge list resource.
        :type type: SecurityAgentProceduralKnowledgeListType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
