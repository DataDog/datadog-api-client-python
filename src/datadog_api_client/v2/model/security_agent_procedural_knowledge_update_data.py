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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_attributes import (
        SecurityAgentProceduralKnowledgeUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import (
        SecurityAgentProceduralKnowledgeType,
    )


class SecurityAgentProceduralKnowledgeUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_attributes import (
            SecurityAgentProceduralKnowledgeUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import (
            SecurityAgentProceduralKnowledgeType,
        )

        return {
            "attributes": (SecurityAgentProceduralKnowledgeUpdateAttributes,),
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
        attributes: SecurityAgentProceduralKnowledgeUpdateAttributes,
        id: str,
        type: SecurityAgentProceduralKnowledgeType,
        **kwargs,
    ):
        """
        The procedure to save.

        :param attributes: Attributes that replace a procedure, also called a playbook.
        :type attributes: SecurityAgentProceduralKnowledgeUpdateAttributes

        :param id: The ID of the procedure. It must match the ID in the path. A request without it returns ``400``.
        :type id: str

        :param type: Type of the procedural knowledge resource.
        :type type: SecurityAgentProceduralKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
