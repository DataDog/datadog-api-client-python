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
    Resource type for Bits Security Analyst situational knowledge.

    :param value: If omitted defaults to "situational_knowledge". Must be one of ["situational_knowledge"].
    :type value: str
    """

    allowed_values = {
        "situational_knowledge",
    }
    SITUATIONAL_KNOWLEDGE: ClassVar["SecurityAgentSituationalKnowledgeType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeType.SITUATIONAL_KNOWLEDGE = SecurityAgentSituationalKnowledgeType(
    "situational_knowledge"
)
