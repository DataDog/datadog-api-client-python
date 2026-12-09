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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_version_attributes import (
        SecurityAgentSituationalKnowledgeVersionAttributes,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_version_type import (
        SecurityAgentSituationalKnowledgeVersionType,
    )


class SecurityAgentSituationalKnowledgeVersionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_version_attributes import (
            SecurityAgentSituationalKnowledgeVersionAttributes,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_version_type import (
            SecurityAgentSituationalKnowledgeVersionType,
        )

        return {
            "attributes": (SecurityAgentSituationalKnowledgeVersionAttributes,),
            "id": (str,),
            "type": (SecurityAgentSituationalKnowledgeVersionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentSituationalKnowledgeVersionAttributes,
        id: str,
        type: SecurityAgentSituationalKnowledgeVersionType,
        **kwargs,
    ):
        """
        A single situational knowledge version entry.

        :param attributes: Attributes of a single situational knowledge version.
        :type attributes: SecurityAgentSituationalKnowledgeVersionAttributes

        :param id: Identifier for the version entry ( ``<knowledge_id>:<version>`` ).
        :type id: str

        :param type: Resource type for a Bits Security Analyst situational knowledge version.
        :type type: SecurityAgentSituationalKnowledgeVersionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
