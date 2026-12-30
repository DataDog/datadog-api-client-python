# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.cloud_workload_security_agent_policy_rule_status_update import (
        CloudWorkloadSecurityAgentPolicyRuleStatusUpdate,
    )


class CloudWorkloadSecurityAgentPolicyUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.cloud_workload_security_agent_policy_rule_status_update import (
            CloudWorkloadSecurityAgentPolicyRuleStatusUpdate,
        )

        return {
            "description": (str,),
            "enabled": (bool,),
            "host_tags": ([str],),
            "host_tags_lists": ([[str]],),
            "name": (str,),
            "rules": ([CloudWorkloadSecurityAgentPolicyRuleStatusUpdate],),
        }

    attribute_map = {
        "description": "description",
        "enabled": "enabled",
        "host_tags": "hostTags",
        "host_tags_lists": "hostTagsLists",
        "name": "name",
        "rules": "rules",
    }

    def __init__(
        self_,
        description: Union[str, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        host_tags: Union[List[str], UnsetType] = unset,
        host_tags_lists: Union[List[List[str]], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        rules: Union[List[CloudWorkloadSecurityAgentPolicyRuleStatusUpdate], UnsetType] = unset,
        **kwargs,
    ):
        """
        Update an existing Cloud Workload Security Agent policy

        :param description: The description of the policy
        :type description: str, optional

        :param enabled: Whether the policy is enabled
        :type enabled: bool, optional

        :param host_tags: The host tags defining where this policy is deployed.
            Deprecated: use ``hostTagsLists`` instead. ``hostTags`` and ``hostTagsLists`` cannot both be set. **Deprecated**.
        :type host_tags: [str], optional

        :param host_tags_lists: The host tags defining where this policy is deployed, the inner values are linked with AND, the outer values
            are linked with OR.
            ``hostTags`` and ``hostTagsLists`` cannot both be set.
        :type host_tags_lists: [[str]], optional

        :param name: The name of the policy. It must be unique: a name already used by another policy returns a ``400`` error.
        :type name: str, optional

        :param rules: The new status of rules in the policy. Each rule ID can appear only once.
            A rule of another custom policy that is not in this policy yet is added to it.
        :type rules: [CloudWorkloadSecurityAgentPolicyRuleStatusUpdate], optional
        """
        if description is not unset:
            kwargs["description"] = description
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if host_tags is not unset:
            kwargs["host_tags"] = host_tags
        if host_tags_lists is not unset:
            kwargs["host_tags_lists"] = host_tags_lists
        if name is not unset:
            kwargs["name"] = name
        if rules is not unset:
            kwargs["rules"] = rules
        super().__init__(kwargs)
