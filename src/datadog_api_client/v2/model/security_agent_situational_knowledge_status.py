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
    Lifecycle status of a situational knowledge entry: `enabled` (active during investigations),
        `disabled` (paused), or `pending_approval` (AI-suggested memory awaiting analyst review).

    :param value: If omitted defaults to "enabled". Must be one of ["enabled", "disabled", "pending_approval"].
    :type value: str
    """

    allowed_values = {
        "enabled",
        "disabled",
        "pending_approval",
    }
    ENABLED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]
    DISABLED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]
    PENDING_APPROVAL: ClassVar["SecurityAgentSituationalKnowledgeStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeStatus.ENABLED = SecurityAgentSituationalKnowledgeStatus("enabled")
SecurityAgentSituationalKnowledgeStatus.DISABLED = SecurityAgentSituationalKnowledgeStatus("disabled")
SecurityAgentSituationalKnowledgeStatus.PENDING_APPROVAL = SecurityAgentSituationalKnowledgeStatus("pending_approval")
