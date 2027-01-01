# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeAuthorType(ModelSimple):
    """
    Who saved this version: `bits` when Bits Security Analyst wrote the entry and no person has changed it since,
        otherwise `user`.

    :param value: Must be one of ["user", "bits"].
    :type value: str
    """

    allowed_values = {
        "user",
        "bits",
    }
    USER: ClassVar["SecurityAgentSituationalKnowledgeAuthorType"]
    BITS: ClassVar["SecurityAgentSituationalKnowledgeAuthorType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeAuthorType.USER = SecurityAgentSituationalKnowledgeAuthorType("user")
SecurityAgentSituationalKnowledgeAuthorType.BITS = SecurityAgentSituationalKnowledgeAuthorType("bits")
