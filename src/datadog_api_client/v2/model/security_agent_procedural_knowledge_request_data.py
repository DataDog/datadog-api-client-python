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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_request_attributes import (
        SecurityAgentProceduralKnowledgeRequestAttributes,
    )
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import (
        SecurityAgentProceduralKnowledgeType,
    )


class SecurityAgentProceduralKnowledgeRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_request_attributes import (
            SecurityAgentProceduralKnowledgeRequestAttributes,
        )
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_type import (
            SecurityAgentProceduralKnowledgeType,
        )

        return {
            "attributes": (SecurityAgentProceduralKnowledgeRequestAttributes,),
            "type": (SecurityAgentProceduralKnowledgeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentProceduralKnowledgeRequestAttributes,
        type: SecurityAgentProceduralKnowledgeType,
        **kwargs,
    ):
        """
        Data of a procedural knowledge entry request.

        :param attributes: The fields of a procedure to save.
        :type attributes: SecurityAgentProceduralKnowledgeRequestAttributes

        :param type: Type of the procedural knowledge entry resource.
        :type type: SecurityAgentProceduralKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
