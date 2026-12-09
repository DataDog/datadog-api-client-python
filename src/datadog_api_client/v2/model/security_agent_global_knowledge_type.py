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
    Resource type for Bits Security Analyst global knowledge.

    :param value: If omitted defaults to "global_knowledge". Must be one of ["global_knowledge"].
    :type value: str
    """

    allowed_values = {
        "global_knowledge",
    }
    GLOBAL_KNOWLEDGE: ClassVar["SecurityAgentGlobalKnowledgeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentGlobalKnowledgeType.GLOBAL_KNOWLEDGE = SecurityAgentGlobalKnowledgeType("global_knowledge")
