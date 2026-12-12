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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_attributes import (
        SecurityAgentSituationalKnowledgeAttributes,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_type import (
        SecurityAgentSituationalKnowledgeType,
    )


class SecurityAgentSituationalKnowledgeData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_attributes import (
            SecurityAgentSituationalKnowledgeAttributes,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_type import (
            SecurityAgentSituationalKnowledgeType,
        )

        return {
            "attributes": (SecurityAgentSituationalKnowledgeAttributes,),
            "id": (str,),
            "type": (SecurityAgentSituationalKnowledgeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentSituationalKnowledgeAttributes,
        id: str,
        type: SecurityAgentSituationalKnowledgeType,
        **kwargs,
    ):
        """
        A situational knowledge entry (a context entry, shown as Situational Context in Datadog).

        :param attributes: Attributes of a situational knowledge entry (a context entry, shown as Situational Context in Datadog).
        :type attributes: SecurityAgentSituationalKnowledgeAttributes

        :param id: The ID of the entry.
        :type id: str

        :param type: Type of the situational knowledge resource.
        :type type: SecurityAgentSituationalKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
