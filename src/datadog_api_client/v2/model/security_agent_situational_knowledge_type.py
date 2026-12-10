# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeType(ModelSimple):
    """
    Type of the situational knowledge entry resource.

    :param value: If omitted defaults to "bits-ai-analyst-situational-knowledge". Must be one of ["bits-ai-analyst-situational-knowledge"].
    :type value: str
    """

    allowed_values = {
        "bits-ai-analyst-situational-knowledge",
    }
    BITS_AI_ANALYST_SITUATIONAL_KNOWLEDGE: ClassVar["SecurityAgentSituationalKnowledgeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeType.BITS_AI_ANALYST_SITUATIONAL_KNOWLEDGE = SecurityAgentSituationalKnowledgeType(
    "bits-ai-analyst-situational-knowledge"
)
