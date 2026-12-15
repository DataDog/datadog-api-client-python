# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class EscalationTarget(ModelComposed):
    def __init__(self, **kwargs):
        """
        Represents an escalation target, which can be a team, user, schedule, configured schedule target, or agent target. Agent targets are in preview and are subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.

        :param id: Specifies the unique identifier of the team resource.
        :type id: str

        :param type: Indicates that the resource is of type `teams`.
        :type type: TeamTargetType
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_incident_response.v2.model.team_target import TeamTarget
        from datadog_api_client_incident_response.v2.model.user_target import UserTarget
        from datadog_api_client_incident_response.v2.model.schedule_target import ScheduleTarget
        from datadog_api_client_incident_response.v2.model.configured_schedule_target import ConfiguredScheduleTarget
        from datadog_api_client_incident_response.v2.model.agent_target import AgentTarget

        return {
            "oneOf": [
                TeamTarget,
                UserTarget,
                ScheduleTarget,
                ConfiguredScheduleTarget,
                AgentTarget,
            ],
        }
