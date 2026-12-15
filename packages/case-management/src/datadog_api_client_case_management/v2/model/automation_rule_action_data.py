# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.automation_rule_action_integration_type import (
        AutomationRuleActionIntegrationType,
    )


class AutomationRuleActionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.automation_rule_action_integration_type import (
            AutomationRuleActionIntegrationType,
        )

        return {
            "agent_type": (str,),
            "assigned_agent_id": (str,),
            "handle": (str,),
            "integration_type": (AutomationRuleActionIntegrationType,),
            "template_id": (UUID,),
        }

    attribute_map = {
        "agent_type": "agent_type",
        "assigned_agent_id": "assigned_agent_id",
        "handle": "handle",
        "integration_type": "integration_type",
        "template_id": "template_id",
    }
    read_only_vars = {
        "integration_type",
    }

    def __init__(
        self_,
        agent_type: Union[str, UnsetType] = unset,
        assigned_agent_id: Union[str, UnsetType] = unset,
        handle: Union[str, UnsetType] = unset,
        integration_type: Union[AutomationRuleActionIntegrationType, UnsetType] = unset,
        template_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Configuration for the action to execute, dependent on the action type.

        :param agent_type: The type of AI agent to assign. Required when the action type is ``ASSIGN_AGENT``.
        :type agent_type: str, optional

        :param assigned_agent_id: The identifier of the AI agent to assign to the work item. Required when the action type is ``ASSIGN_AGENT``.
        :type assigned_agent_id: str, optional

        :param handle: The handle of the Datadog workflow to execute. Required when the action type is ``EXECUTE_WORKFLOW``.
        :type handle: str, optional

        :param integration_type: Target third-party integration type for a ``ROUTE_TO_INTEGRATION`` action. Derived server-side from the referenced integration template.
        :type integration_type: AutomationRuleActionIntegrationType, optional

        :param template_id: Identifier of the integration template to route matching work items to. Required when the action type is ``ROUTE_TO_INTEGRATION``.
        :type template_id: UUID, optional
        """
        if agent_type is not unset:
            kwargs["agent_type"] = agent_type
        if assigned_agent_id is not unset:
            kwargs["assigned_agent_id"] = assigned_agent_id
        if handle is not unset:
            kwargs["handle"] = handle
        if integration_type is not unset:
            kwargs["integration_type"] = integration_type
        if template_id is not unset:
            kwargs["template_id"] = template_id
        super().__init__(kwargs)
