# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentProceduralKnowledgeEntryStatus(ModelSimple):
    """
    The status of a saved procedure. Bits Security Analyst follows `enabled` procedures only.

    :param value: Must be one of ["enabled", "disabled", "deleted"].
    :type value: str
    """

    allowed_values = {
        "enabled",
        "disabled",
        "deleted",
    }
    ENABLED: ClassVar["SecurityAgentProceduralKnowledgeEntryStatus"]
    DISABLED: ClassVar["SecurityAgentProceduralKnowledgeEntryStatus"]
    DELETED: ClassVar["SecurityAgentProceduralKnowledgeEntryStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentProceduralKnowledgeEntryStatus.ENABLED = SecurityAgentProceduralKnowledgeEntryStatus("enabled")
SecurityAgentProceduralKnowledgeEntryStatus.DISABLED = SecurityAgentProceduralKnowledgeEntryStatus("disabled")
SecurityAgentProceduralKnowledgeEntryStatus.DELETED = SecurityAgentProceduralKnowledgeEntryStatus("deleted")
