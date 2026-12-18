# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.cloud_workload_security_agent_rule_action import (
        CloudWorkloadSecurityAgentRuleAction,
    )


class CloudWorkloadSecurityAgentRuleCreateAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 1000,
        },
        "expression": {
            "max_length": 4096,
        },
        "group_id": {
            "max_length": 255,
        },
        "name": {
            "max_length": 255,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_workload_security_agent_rule_action import (
            CloudWorkloadSecurityAgentRuleAction,
        )

        return {
            "actions": ([CloudWorkloadSecurityAgentRuleAction],),
            "agent_version": (str,),
            "description": (str,),
            "disabled": ([str],),
            "enabled": (bool,),
            "every": (int,),
            "expression": (str,),
            "filters": ([str],),
            "group_id": (str,),
            "monitoring": ([str],),
            "name": (str,),
            "policy_id": (str,),
            "product_tags": ([str],),
            "silent": (bool,),
        }

    attribute_map = {
        "actions": "actions",
        "agent_version": "agent_version",
        "description": "description",
        "disabled": "disabled",
        "enabled": "enabled",
        "every": "every",
        "expression": "expression",
        "filters": "filters",
        "group_id": "group_id",
        "monitoring": "monitoring",
        "name": "name",
        "policy_id": "policy_id",
        "product_tags": "product_tags",
        "silent": "silent",
    }

    def __init__(
        self_,
        expression: str,
        name: str,
        actions: Union[List[CloudWorkloadSecurityAgentRuleAction], none_type, UnsetType] = unset,
        agent_version: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        disabled: Union[List[str], UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        every: Union[int, UnsetType] = unset,
        filters: Union[List[str], UnsetType] = unset,
        group_id: Union[str, UnsetType] = unset,
        monitoring: Union[List[str], UnsetType] = unset,
        policy_id: Union[str, UnsetType] = unset,
        product_tags: Union[List[str], UnsetType] = unset,
        silent: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Create a new Cloud Workload Security Agent rule.

        :param actions: The array of actions the rule can perform if triggered
        :type actions: [CloudWorkloadSecurityAgentRuleAction], none_type, optional

        :param agent_version: Constrain the rule to specific versions of the Datadog Agent.
        :type agent_version: str, optional

        :param description: The description of the Agent rule, at most 1000 characters long.
        :type description: str, optional

        :param disabled: The disabled policies that the rule belongs to. Cannot be combined with ``policy_id``.
        :type disabled: [str], optional

        :param enabled: Whether the Agent rule is enabled.
            Without ``monitoring`` or ``disabled`` , it applies to the policy set by ``policy_id`` (or the ``CWS_CUSTOM-canary``
            policy). When not set, the rule is created disabled, unless it has a ``kill`` or ``network_filter`` action
            that is not disabled.
            With ``monitoring`` or ``disabled`` , the rule is enabled in the ``monitoring`` policies and disabled in the
            ``disabled`` policies when ``enabled`` is not set or is ``true`` ; ``false`` disables it in every listed policy.
        :type enabled: bool, optional

        :param every: The rate limiting duration of the Agent rule, in nanoseconds.
        :type every: int, optional

        :param expression: The SECL expression of the Agent rule, at most 4096 characters long. See `Agent expressions <https://docs.datadoghq.com/security/workload_protection/agent_expressions/>`_.
        :type expression: str

        :param filters: The platforms the Agent rule is supported on. At most one filter is allowed: ``os == "linux"`` or ``os ==
            "windows"`` ,
            optionally combined with conditions as ``(<conditions>) && (os == "linux")``. Defaults to ``os == "linux"``.
        :type filters: [str], optional

        :param group_id: The group of rules the Agent rule belongs to. It can only contain alphanumeric characters and underscores, and is at most 255 characters long.
        :type group_id: str, optional

        :param monitoring: The monitoring policies that the rule belongs to. Cannot be combined with ``policy_id``.
        :type monitoring: [str], optional

        :param name: The name of the Agent rule. It can only contain alphanumeric characters and underscores, and is at most 255
            characters long.
            It must be unique: a name already used by another rule, ignoring case, returns a ``400`` error.
        :type name: str

        :param policy_id: The ID of the policy where the Agent rule is saved. Cannot be combined with ``monitoring`` or ``disabled``.
            An unknown policy ID returns a ``404`` error.
        :type policy_id: str, optional

        :param product_tags: The list of product tags associated with the rule.
        :type product_tags: [str], optional

        :param silent: Whether the rule is silent.
        :type silent: bool, optional
        """
        if actions is not unset:
            kwargs["actions"] = actions
        if agent_version is not unset:
            kwargs["agent_version"] = agent_version
        if description is not unset:
            kwargs["description"] = description
        if disabled is not unset:
            kwargs["disabled"] = disabled
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if every is not unset:
            kwargs["every"] = every
        if filters is not unset:
            kwargs["filters"] = filters
        if group_id is not unset:
            kwargs["group_id"] = group_id
        if monitoring is not unset:
            kwargs["monitoring"] = monitoring
        if policy_id is not unset:
            kwargs["policy_id"] = policy_id
        if product_tags is not unset:
            kwargs["product_tags"] = product_tags
        if silent is not unset:
            kwargs["silent"] = silent
        super().__init__(kwargs)

        self_.expression = expression
        self_.name = name
