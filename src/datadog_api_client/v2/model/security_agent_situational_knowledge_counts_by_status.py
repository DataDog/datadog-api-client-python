# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentSituationalKnowledgeCountsByStatus(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "disabled": (int,),
            "enabled": (int,),
            "pending_approval": (int,),
        }

    attribute_map = {
        "disabled": "disabled",
        "enabled": "enabled",
        "pending_approval": "pending_approval",
    }

    def __init__(self_, disabled: int, enabled: int, pending_approval: int, **kwargs):
        """
        Counts of non-deleted situational knowledge entries grouped by status.

        :param disabled: Number of disabled situational knowledge entries.
        :type disabled: int

        :param enabled: Number of enabled situational knowledge entries.
        :type enabled: int

        :param pending_approval: Number of AI-suggested entries pending approval.
        :type pending_approval: int
        """
        super().__init__(kwargs)

        self_.disabled = disabled
        self_.enabled = enabled
        self_.pending_approval = pending_approval
