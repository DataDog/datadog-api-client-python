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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_update_attributes import (
        SecurityAgentSituationalKnowledgeUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_type import (
        SecurityAgentSituationalKnowledgeType,
    )


class SecurityAgentSituationalKnowledgeUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_update_attributes import (
            SecurityAgentSituationalKnowledgeUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_type import (
            SecurityAgentSituationalKnowledgeType,
        )

        return {
            "attributes": (SecurityAgentSituationalKnowledgeUpdateAttributes,),
            "type": (SecurityAgentSituationalKnowledgeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentSituationalKnowledgeUpdateAttributes,
        type: SecurityAgentSituationalKnowledgeType,
        **kwargs,
    ):
        """
        Request data for updating a situational knowledge entry.

        :param attributes: Attributes for partially updating a situational knowledge entry.
        :type attributes: SecurityAgentSituationalKnowledgeUpdateAttributes

        :param type: Resource type for Bits Security Analyst situational knowledge.
        :type type: SecurityAgentSituationalKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
