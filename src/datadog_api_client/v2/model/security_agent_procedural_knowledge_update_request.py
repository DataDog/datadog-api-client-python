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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_data import (
        SecurityAgentProceduralKnowledgeUpdateData,
    )


class SecurityAgentProceduralKnowledgeUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_update_data import (
            SecurityAgentProceduralKnowledgeUpdateData,
        )

        return {
            "data": (SecurityAgentProceduralKnowledgeUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentProceduralKnowledgeUpdateData, **kwargs):
        """
        Request to replace a procedure.

        :param data: The procedure to save.
        :type data: SecurityAgentProceduralKnowledgeUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
