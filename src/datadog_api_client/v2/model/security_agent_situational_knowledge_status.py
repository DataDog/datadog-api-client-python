# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeStatus(ModelSimple):
    """
    The status of an entry. Bits Security Analyst reads `enabled` entries only. These operations only ever
        return `enabled` or `disabled`: entries awaiting review in Datadog never appear in them. An entry past its
        `expiration_time` keeps its status, and Bits Security Analyst no longer reads it.

    :param value: Must be one of ["enabled", "disabled"].
    :type value: str
    """

    allowed_values = {
        "enabled",
        "disabled",
    }
    ENABLED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]
    DISABLED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeStatus.ENABLED = SecurityAgentSituationalKnowledgeStatus("enabled")
SecurityAgentSituationalKnowledgeStatus.DISABLED = SecurityAgentSituationalKnowledgeStatus("disabled")
