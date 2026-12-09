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
    from datadog_api_client.v2.model.security_agent_global_knowledge_update_attributes import (
        SecurityAgentGlobalKnowledgeUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_global_knowledge_type import SecurityAgentGlobalKnowledgeType


class SecurityAgentGlobalKnowledgeUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_global_knowledge_update_attributes import (
            SecurityAgentGlobalKnowledgeUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_global_knowledge_type import SecurityAgentGlobalKnowledgeType

        return {
            "attributes": (SecurityAgentGlobalKnowledgeUpdateAttributes,),
            "type": (SecurityAgentGlobalKnowledgeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentGlobalKnowledgeUpdateAttributes,
        type: SecurityAgentGlobalKnowledgeType,
        **kwargs,
    ):
        """
        Request data for updating global knowledge.

        :param attributes: Attributes for updating the organization's global knowledge document.
        :type attributes: SecurityAgentGlobalKnowledgeUpdateAttributes

        :param type: Resource type for Bits Security Analyst global knowledge.
        :type type: SecurityAgentGlobalKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
