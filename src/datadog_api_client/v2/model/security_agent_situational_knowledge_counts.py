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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_attributes import (
        SecurityAgentSituationalKnowledgeCountsAttributes,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_type import (
        SecurityAgentSituationalKnowledgeCountsType,
    )


class SecurityAgentSituationalKnowledgeCounts(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_attributes import (
            SecurityAgentSituationalKnowledgeCountsAttributes,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_type import (
            SecurityAgentSituationalKnowledgeCountsType,
        )

        return {
            "attributes": (SecurityAgentSituationalKnowledgeCountsAttributes,),
            "id": (str,),
            "type": (SecurityAgentSituationalKnowledgeCountsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentSituationalKnowledgeCountsAttributes,
        id: str,
        type: SecurityAgentSituationalKnowledgeCountsType,
        **kwargs,
    ):
        """
        Situational knowledge entry counts.

        :param attributes: Attributes of situational knowledge entry counts.
        :type attributes: SecurityAgentSituationalKnowledgeCountsAttributes

        :param id: The organization ID.
        :type id: str

        :param type: Type of the situational knowledge counts resource.
        :type type: SecurityAgentSituationalKnowledgeCountsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
