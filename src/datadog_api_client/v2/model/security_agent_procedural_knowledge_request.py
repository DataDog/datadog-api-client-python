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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_request_data import (
        SecurityAgentProceduralKnowledgeRequestData,
    )


class SecurityAgentProceduralKnowledgeRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_request_data import (
            SecurityAgentProceduralKnowledgeRequestData,
        )

        return {
            "data": (SecurityAgentProceduralKnowledgeRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentProceduralKnowledgeRequestData, **kwargs):
        """
        Request to create or replace a procedure.

        :param data: Data of a procedural knowledge entry request.
        :type data: SecurityAgentProceduralKnowledgeRequestData
        """
        super().__init__(kwargs)

        self_.data = data
