# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_workload_protection.v2.model.cloud_workload_security_agent_rule_action import (
        CloudWorkloadSecurityAgentRuleAction,
    )
    from datadog_api_client_workload_protection.v2.model.cloud_workload_security_agent_rule_creator_attributes import (
        CloudWorkloadSecurityAgentRuleCreatorAttributes,
    )
    from datadog_api_client_workload_protection.v2.model.cloud_workload_security_agent_rule_updater_attributes import (
        CloudWorkloadSecurityAgentRuleUpdaterAttributes,
    )


class CloudWorkloadSecurityAgentRuleAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_workload_protection.v2.model.cloud_workload_security_agent_rule_action import (
            CloudWorkloadSecurityAgentRuleAction,
        )
        from datadog_api_client_workload_protection.v2.model.cloud_workload_security_agent_rule_creator_attributes import (
            CloudWorkloadSecurityAgentRuleCreatorAttributes,
        )
        from datadog_api_client_workload_protection.v2.model.cloud_workload_security_agent_rule_updater_attributes import (
            CloudWorkloadSecurityAgentRuleUpdaterAttributes,
        )

        return {
            "actions": ([CloudWorkloadSecurityAgentRuleAction],),
            "agent_constraint": (str,),
            "agent_version": (str,),
            "blocking": ([str],),
            "category": (str,),
            "creation_author_uu_id": (str,),
            "creation_date": (int,),
            "creator": (CloudWorkloadSecurityAgentRuleCreatorAttributes,),
            "default_rule": (bool,),
            "description": (str,),
            "disabled": ([str],),
            "enabled": (bool,),
            "every": (int,),
            "expression": (str,),
            "filters": ([str],),
            "group_id": (str,),
            "monitoring": ([str],),
            "name": (str,),
            "product_tags": ([str],),
            "silent": (bool,),
            "update_author_uu_id": (str,),
            "update_date": (int,),
            "updated_at": (int,),
            "updater": (CloudWorkloadSecurityAgentRuleUpdaterAttributes,),
            "version": (int,),
        }

    attribute_map = {
        "actions": "actions",
        "agent_constraint": "agentConstraint",
        "agent_version": "agent_version",
        "blocking": "blocking",
        "category": "category",
        "creation_author_uu_id": "creationAuthorUuId",
        "creation_date": "creationDate",
        "creator": "creator",
        "default_rule": "defaultRule",
        "description": "description",
        "disabled": "disabled",
        "enabled": "enabled",
        "every": "every",
        "expression": "expression",
        "filters": "filters",
        "group_id": "group_id",
        "monitoring": "monitoring",
        "name": "name",
        "product_tags": "product_tags",
        "silent": "silent",
        "update_author_uu_id": "updateAuthorUuId",
        "update_date": "updateDate",
        "updated_at": "updatedAt",
        "updater": "updater",
        "version": "version",
    }

    def __init__(
        self_,
        actions: Union[List[CloudWorkloadSecurityAgentRuleAction], none_type, UnsetType] = unset,
        agent_constraint: Union[str, UnsetType] = unset,
        agent_version: Union[str, UnsetType] = unset,
        blocking: Union[List[str], UnsetType] = unset,
        category: Union[str, UnsetType] = unset,
        creation_author_uu_id: Union[str, UnsetType] = unset,
        creation_date: Union[int, UnsetType] = unset,
        creator: Union[CloudWorkloadSecurityAgentRuleCreatorAttributes, UnsetType] = unset,
        default_rule: Union[bool, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        disabled: Union[List[str], UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        every: Union[int, UnsetType] = unset,
        expression: Union[str, UnsetType] = unset,
        filters: Union[List[str], UnsetType] = unset,
        group_id: Union[str, UnsetType] = unset,
        monitoring: Union[List[str], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        product_tags: Union[List[str], UnsetType] = unset,
        silent: Union[bool, UnsetType] = unset,
        update_author_uu_id: Union[str, UnsetType] = unset,
        update_date: Union[int, UnsetType] = unset,
        updated_at: Union[int, UnsetType] = unset,
        updater: Union[CloudWorkloadSecurityAgentRuleUpdaterAttributes, UnsetType] = unset,
        version: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        A Cloud Workload Security Agent rule returned by the API

        :param actions: The array of actions the rule can perform if triggered
        :type actions: [CloudWorkloadSecurityAgentRuleAction], none_type, optional

        :param agent_constraint: The version of the Agent
        :type agent_constraint: str, optional

        :param agent_version: The version constraint of the Datadog Agent the rule applies to
        :type agent_version: str, optional

        :param blocking: The blocking policies that the rule belongs to
        :type blocking: [str], optional

        :param category: The category of the Agent rule
        :type category: str, optional

        :param creation_author_uu_id: The ID of the user who created the rule
        :type creation_author_uu_id: str, optional

        :param creation_date: When the Agent rule was created, timestamp in milliseconds
        :type creation_date: int, optional

        :param creator: The attributes of the user who created the Agent rule
        :type creator: CloudWorkloadSecurityAgentRuleCreatorAttributes, optional

        :param default_rule: Whether the rule is included by default
        :type default_rule: bool, optional

        :param description: The description of the Agent rule
        :type description: str, optional

        :param disabled: The disabled policies that the rule belongs to
        :type disabled: [str], optional

        :param enabled: Whether the Agent rule is enabled
        :type enabled: bool, optional

        :param every: The rate limiting duration of the Agent rule, in nanoseconds
        :type every: int, optional

        :param expression: The SECL expression of the Agent rule
        :type expression: str, optional

        :param filters: The platforms the Agent rule is supported on
        :type filters: [str], optional

        :param group_id: The group of rules the Agent rule belongs to
        :type group_id: str, optional

        :param monitoring: The monitoring policies that the rule belongs to
        :type monitoring: [str], optional

        :param name: The name of the Agent rule
        :type name: str, optional

        :param product_tags: The list of product tags associated with the rule
        :type product_tags: [str], optional

        :param silent: Whether the rule is silent.
        :type silent: bool, optional

        :param update_author_uu_id: The ID of the user who updated the rule
        :type update_author_uu_id: str, optional

        :param update_date: Timestamp in milliseconds when the Agent rule was last updated
        :type update_date: int, optional

        :param updated_at: When the Agent rule was last updated, timestamp in milliseconds
        :type updated_at: int, optional

        :param updater: The attributes of the user who last updated the Agent rule
        :type updater: CloudWorkloadSecurityAgentRuleUpdaterAttributes, optional

        :param version: The version of the Agent rule
        :type version: int, optional
        """
        if actions is not unset:
            kwargs["actions"] = actions
        if agent_constraint is not unset:
            kwargs["agent_constraint"] = agent_constraint
        if agent_version is not unset:
            kwargs["agent_version"] = agent_version
        if blocking is not unset:
            kwargs["blocking"] = blocking
        if category is not unset:
            kwargs["category"] = category
        if creation_author_uu_id is not unset:
            kwargs["creation_author_uu_id"] = creation_author_uu_id
        if creation_date is not unset:
            kwargs["creation_date"] = creation_date
        if creator is not unset:
            kwargs["creator"] = creator
        if default_rule is not unset:
            kwargs["default_rule"] = default_rule
        if description is not unset:
            kwargs["description"] = description
        if disabled is not unset:
            kwargs["disabled"] = disabled
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if every is not unset:
            kwargs["every"] = every
        if expression is not unset:
            kwargs["expression"] = expression
        if filters is not unset:
            kwargs["filters"] = filters
        if group_id is not unset:
            kwargs["group_id"] = group_id
        if monitoring is not unset:
            kwargs["monitoring"] = monitoring
        if name is not unset:
            kwargs["name"] = name
        if product_tags is not unset:
            kwargs["product_tags"] = product_tags
        if silent is not unset:
            kwargs["silent"] = silent
        if update_author_uu_id is not unset:
            kwargs["update_author_uu_id"] = update_author_uu_id
        if update_date is not unset:
            kwargs["update_date"] = update_date
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if updater is not unset:
            kwargs["updater"] = updater
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)
