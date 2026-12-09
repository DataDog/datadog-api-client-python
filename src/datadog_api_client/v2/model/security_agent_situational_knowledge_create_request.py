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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_create_data import (
        SecurityAgentSituationalKnowledgeCreateData,
    )


class SecurityAgentSituationalKnowledgeCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_create_data import (
            SecurityAgentSituationalKnowledgeCreateData,
        )

        return {
            "data": (SecurityAgentSituationalKnowledgeCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentSituationalKnowledgeCreateData, **kwargs):
        """
        Request payload for creating a situational knowledge entry.

        :param data: Request data for creating a situational knowledge entry.
        :type data: SecurityAgentSituationalKnowledgeCreateData
        """
        super().__init__(kwargs)

        self_.data = data
