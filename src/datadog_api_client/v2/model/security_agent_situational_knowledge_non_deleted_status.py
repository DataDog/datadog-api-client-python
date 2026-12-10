# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeNonDeletedStatus(ModelSimple):
    """
    A status other than `deleted`. To save: a new entry must be `enabled` or `disabled`, and `pending_approval`
        is only accepted when updating an entry that is already pending.

    :param value: Must be one of ["pending_approval", "enabled", "disabled"].
    :type value: str
    """

    allowed_values = {
        "pending_approval",
        "enabled",
        "disabled",
    }
    PENDING_APPROVAL: ClassVar["SecurityAgentSituationalKnowledgeNonDeletedStatus"]
    ENABLED: ClassVar["SecurityAgentSituationalKnowledgeNonDeletedStatus"]
    DISABLED: ClassVar["SecurityAgentSituationalKnowledgeNonDeletedStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeNonDeletedStatus.PENDING_APPROVAL = SecurityAgentSituationalKnowledgeNonDeletedStatus(
    "pending_approval"
)
SecurityAgentSituationalKnowledgeNonDeletedStatus.ENABLED = SecurityAgentSituationalKnowledgeNonDeletedStatus("enabled")
SecurityAgentSituationalKnowledgeNonDeletedStatus.DISABLED = SecurityAgentSituationalKnowledgeNonDeletedStatus(
    "disabled"
)
