# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentProceduralKnowledgeType(ModelSimple):
    """
    Type of the procedural knowledge entry resource.

    :param value: If omitted defaults to "bits-ai-analyst-procedural-knowledge". Must be one of ["bits-ai-analyst-procedural-knowledge"].
    :type value: str
    """

    allowed_values = {
        "bits-ai-analyst-procedural-knowledge",
    }
    BITS_AI_ANALYST_PROCEDURAL_KNOWLEDGE: ClassVar["SecurityAgentProceduralKnowledgeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentProceduralKnowledgeType.BITS_AI_ANALYST_PROCEDURAL_KNOWLEDGE = SecurityAgentProceduralKnowledgeType(
    "bits-ai-analyst-procedural-knowledge"
)
