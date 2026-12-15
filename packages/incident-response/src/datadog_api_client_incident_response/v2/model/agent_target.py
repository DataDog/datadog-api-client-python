# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.agent_target_type import AgentTargetType


class AgentTarget(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.agent_target_type import AgentTargetType

        return {
            "id": (str,),
            "type": (AgentTargetType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: AgentTargetType, **kwargs):
        """
        Relationship reference to an agent escalation target. This feature is in preview and is subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.

        :param id: Specifies the unique identifier of the agent target. This feature is in preview and is subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.
        :type id: str

        :param type: Indicates that the resource is an ``agent`` target. This feature is in preview and is subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.
        :type type: AgentTargetType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
