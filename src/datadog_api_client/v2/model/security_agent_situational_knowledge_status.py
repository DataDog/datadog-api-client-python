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
    The status of an entry. Bits Security Analyst reads `enabled` entries only. `pending_approval` marks an entry
        Bits Security Analyst suggested, which waits for review. `deleted` is only returned by the delete endpoint.

    :param value: Must be one of ["pending_approval", "enabled", "disabled", "deleted"].
    :type value: str
    """

    allowed_values = {
        "pending_approval",
        "enabled",
        "disabled",
        "deleted",
    }
    PENDING_APPROVAL: ClassVar["SecurityAgentSituationalKnowledgeStatus"]
    ENABLED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]
    DISABLED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]
    DELETED: ClassVar["SecurityAgentSituationalKnowledgeStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeStatus.PENDING_APPROVAL = SecurityAgentSituationalKnowledgeStatus("pending_approval")
SecurityAgentSituationalKnowledgeStatus.ENABLED = SecurityAgentSituationalKnowledgeStatus("enabled")
SecurityAgentSituationalKnowledgeStatus.DISABLED = SecurityAgentSituationalKnowledgeStatus("disabled")
SecurityAgentSituationalKnowledgeStatus.DELETED = SecurityAgentSituationalKnowledgeStatus("deleted")
