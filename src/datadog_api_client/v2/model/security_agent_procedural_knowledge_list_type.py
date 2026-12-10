# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentProceduralKnowledgeListType(ModelSimple):
    """
    Type of the procedural knowledge list resource.

    :param value: If omitted defaults to "bits-ai-analyst-procedural-knowledge-list". Must be one of ["bits-ai-analyst-procedural-knowledge-list"].
    :type value: str
    """

    allowed_values = {
        "bits-ai-analyst-procedural-knowledge-list",
    }
    BITS_AI_ANALYST_PROCEDURAL_KNOWLEDGE_LIST: ClassVar["SecurityAgentProceduralKnowledgeListType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentProceduralKnowledgeListType.BITS_AI_ANALYST_PROCEDURAL_KNOWLEDGE_LIST = (
    SecurityAgentProceduralKnowledgeListType("bits-ai-analyst-procedural-knowledge-list")
)
