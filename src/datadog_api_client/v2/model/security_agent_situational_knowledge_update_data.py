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
        attributes: SecurityAgentSituationalKnowledgeUpdateAttributes,
        id: str,
        type: SecurityAgentSituationalKnowledgeType,
        **kwargs,
    ):
        """
        The situational knowledge entry to save.

        :param attributes: Attributes that replace a situational knowledge entry (a context entry, shown as Situational Context in
            Datadog).
        :type attributes: SecurityAgentSituationalKnowledgeUpdateAttributes

        :param id: The ID of the entry. It must match the ID in the path. A request without it returns ``400``.
        :type id: str

        :param type: Type of the situational knowledge resource.
        :type type: SecurityAgentSituationalKnowledgeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
