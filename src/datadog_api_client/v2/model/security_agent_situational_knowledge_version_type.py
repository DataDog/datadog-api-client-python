# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeVersionType(ModelSimple):
    """
    Resource type for a Bits Security Analyst situational knowledge version.

    :param value: If omitted defaults to "situational_knowledge_version". Must be one of ["situational_knowledge_version"].
    :type value: str
    """

    allowed_values = {
        "situational_knowledge_version",
    }
    SITUATIONAL_KNOWLEDGE_VERSION: ClassVar["SecurityAgentSituationalKnowledgeVersionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeVersionType.SITUATIONAL_KNOWLEDGE_VERSION = (
    SecurityAgentSituationalKnowledgeVersionType("situational_knowledge_version")
)
