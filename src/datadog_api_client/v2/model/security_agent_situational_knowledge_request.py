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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_request_data import (
        SecurityAgentSituationalKnowledgeRequestData,
    )


class SecurityAgentSituationalKnowledgeRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_request_data import (
            SecurityAgentSituationalKnowledgeRequestData,
        )

        return {
            "data": (SecurityAgentSituationalKnowledgeRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentSituationalKnowledgeRequestData, **kwargs):
        """
        Request to create or replace a situational knowledge entry.

        :param data: Data of a situational knowledge entry request.
        :type data: SecurityAgentSituationalKnowledgeRequestData
        """
        super().__init__(kwargs)

        self_.data = data
