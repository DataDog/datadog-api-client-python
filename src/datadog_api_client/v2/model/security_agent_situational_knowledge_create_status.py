# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeCreateStatus(ModelSimple):
    """
    Initial status of a new situational knowledge entry, `enabled` (active during investigations) or `disabled` (paused).

    :param value: If omitted defaults to "enabled". Must be one of ["enabled", "disabled"].
    :type value: str
    """

    allowed_values = {
        "enabled",
        "disabled",
    }
    ENABLED: ClassVar["SecurityAgentSituationalKnowledgeCreateStatus"]
    DISABLED: ClassVar["SecurityAgentSituationalKnowledgeCreateStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeCreateStatus.ENABLED = SecurityAgentSituationalKnowledgeCreateStatus("enabled")
SecurityAgentSituationalKnowledgeCreateStatus.DISABLED = SecurityAgentSituationalKnowledgeCreateStatus("disabled")
