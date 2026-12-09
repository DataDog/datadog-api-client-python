# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentGlobalKnowledgeVersionType(ModelSimple):
    """
    Resource type for a Bits Security Analyst global knowledge version.

    :param value: If omitted defaults to "global_knowledge_version". Must be one of ["global_knowledge_version"].
    :type value: str
    """

    allowed_values = {
        "global_knowledge_version",
    }
    GLOBAL_KNOWLEDGE_VERSION: ClassVar["SecurityAgentGlobalKnowledgeVersionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentGlobalKnowledgeVersionType.GLOBAL_KNOWLEDGE_VERSION = SecurityAgentGlobalKnowledgeVersionType(
    "global_knowledge_version"
)
