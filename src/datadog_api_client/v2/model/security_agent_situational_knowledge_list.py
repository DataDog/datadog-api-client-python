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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_list_attributes import (
        SecurityAgentSituationalKnowledgeListAttributes,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_list_type import (
        SecurityAgentSituationalKnowledgeListType,
    )


class SecurityAgentSituationalKnowledgeList(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_list_attributes import (
            SecurityAgentSituationalKnowledgeListAttributes,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_list_type import (
            SecurityAgentSituationalKnowledgeListType,
        )

        return {
            "attributes": (SecurityAgentSituationalKnowledgeListAttributes,),
            "id": (str,),
            "type": (SecurityAgentSituationalKnowledgeListType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentSituationalKnowledgeListAttributes,
        id: str,
        type: SecurityAgentSituationalKnowledgeListType,
        **kwargs,
    ):
        """
        A page of situational knowledge entries.

        :param attributes: Attributes of a page of situational knowledge entries.
        :type attributes: SecurityAgentSituationalKnowledgeListAttributes

        :param id: The organization ID.
        :type id: str

        :param type: Type of the situational knowledge list resource.
        :type type: SecurityAgentSituationalKnowledgeListType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
