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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_attributes import (
        SecurityAgentProceduralKnowledgeAttributes,
    )
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import (
        SecurityAgentProceduralKnowledgeType,
    )


class SecurityAgentProceduralKnowledge(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_attributes import (
            SecurityAgentProceduralKnowledgeAttributes,
        )
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import (
            SecurityAgentProceduralKnowledgeType,
        )

        return {
            "attributes": (SecurityAgentProceduralKnowledgeAttributes,),
            "id": (str,),
            "type": (SecurityAgentProceduralKnowledgeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentProceduralKnowledgeAttributes,
        id: str,
        type: SecurityAgentProceduralKnowledgeType,
        **kwargs,
    ):
        """
        A procedural knowledge entry resource.

        :param attributes: Attributes of a procedural knowledge entry response.
        :type attributes: SecurityAgentProceduralKnowledgeAttributes

        :param id: The ID of the procedure.
        :type id: str

        :param type: Type of the procedural knowledge entry resource.
        :type type: SecurityAgentProceduralKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
