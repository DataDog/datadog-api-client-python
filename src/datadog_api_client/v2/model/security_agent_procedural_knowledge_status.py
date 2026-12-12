# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentProceduralKnowledgeStatus(ModelSimple):
    """
    The status of a procedure. Bits Security Analyst follows `enabled` procedures only. These operations only
        ever return `enabled` or `disabled`: entries awaiting review in Datadog never appear in them.

    :param value: Must be one of ["enabled", "disabled"].
    :type value: str
    """

    allowed_values = {
        "enabled",
        "disabled",
    }
    ENABLED: ClassVar["SecurityAgentProceduralKnowledgeStatus"]
    DISABLED: ClassVar["SecurityAgentProceduralKnowledgeStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentProceduralKnowledgeStatus.ENABLED = SecurityAgentProceduralKnowledgeStatus("enabled")
SecurityAgentProceduralKnowledgeStatus.DISABLED = SecurityAgentProceduralKnowledgeStatus("disabled")
