# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentGlobalKnowledgeType(ModelSimple):
    """
    Type of the global knowledge resource.

    :param value: If omitted defaults to "bits-ai-analyst-global-knowledge". Must be one of ["bits-ai-analyst-global-knowledge"].
    :type value: str
    """

    allowed_values = {
        "bits-ai-analyst-global-knowledge",
    }
    BITS_AI_ANALYST_GLOBAL_KNOWLEDGE: ClassVar["SecurityAgentGlobalKnowledgeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentGlobalKnowledgeType.BITS_AI_ANALYST_GLOBAL_KNOWLEDGE = SecurityAgentGlobalKnowledgeType(
    "bits-ai-analyst-global-knowledge"
)
