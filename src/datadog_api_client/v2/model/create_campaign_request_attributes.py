# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
    from datadog_api_client.v2.model.campaign_priority import CampaignPriority
    from datadog_api_client.v2.model.campaign_status import CampaignStatus


class CreateCampaignRequestAttributes(ModelNormal):
    validations = {
        "entity_scope": {
            "max_length": 2000,
        },
        "guidance": {
            "max_length": 20000,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.scorecard_policy_scope import ScorecardPolicyScope
        from datadog_api_client.v2.model.campaign_priority import CampaignPriority
        from datadog_api_client.v2.model.campaign_status import CampaignStatus

        return {
            "description": (str,),
            "due_date": (datetime,),
            "entity_scope": (str,),
            "guidance": (str,),
            "key": (str,),
            "name": (str,),
            "owner_id": (str,),
            "policy_scope": (ScorecardPolicyScope,),
            "priority": (CampaignPriority,),
            "rule_ids": ([str],),
            "start_date": (datetime,),
            "status": (CampaignStatus,),
        }

    attribute_map = {
        "description": "description",
        "due_date": "due_date",
        "entity_scope": "entity_scope",
        "guidance": "guidance",
        "key": "key",
        "name": "name",
        "owner_id": "owner_id",
        "policy_scope": "policy_scope",
        "priority": "priority",
        "rule_ids": "rule_ids",
        "start_date": "start_date",
        "status": "status",
    }

    def __init__(
        self_,
        key: str,
        name: str,
        owner_id: str,
        rule_ids: List[str],
        start_date: datetime,
        description: Union[str, UnsetType] = unset,
        due_date: Union[datetime, UnsetType] = unset,
        entity_scope: Union[str, UnsetType] = unset,
        guidance: Union[str, UnsetType] = unset,
        policy_scope: Union[ScorecardPolicyScope, UnsetType] = unset,
        priority: Union[CampaignPriority, UnsetType] = unset,
        status: Union[CampaignStatus, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a new campaign. ``status`` defaults to ``not_started``.
        The entities of a campaign are, for each of its rules, the entities in both the rule's scope and the campaign's scope.

        :param description: The description of the campaign.
        :type description: str, optional

        :param due_date: The due date of the campaign.
        :type due_date: datetime, optional

        :param entity_scope: The legacy entity query that filters the entities of the campaign, up to 2,000 characters. Use ``policy_scope`` instead. **Deprecated**.
        :type entity_scope: str, optional

        :param guidance: Guidance for the campaign, up to 20,000 characters.
        :type guidance: str, optional

        :param key: The unique key for the campaign. It cannot be changed later. A key already used in the organization returns 409.
        :type key: str

        :param name: The name of the campaign.
        :type name: str

        :param owner_id: The ID of the team that owns the campaign, a UUID. Datadog checks only the UUID format, not that the team exists.
        :type owner_id: str

        :param policy_scope: The entities a rule or campaign applies to, as one entity query per kind. Replaces ``scope_query`` on rules and ``entity_scope`` on campaigns; do not send both.
        :type policy_scope: ScorecardPolicyScope, optional

        :param priority: The priority of the campaign.
        :type priority: CampaignPriority, optional

        :param rule_ids: Array of rule IDs associated with this campaign.
        :type rule_ids: [str]

        :param start_date: The start date of the campaign.
        :type start_date: datetime

        :param status: The status of the campaign.
        :type status: CampaignStatus, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if due_date is not unset:
            kwargs["due_date"] = due_date
        if entity_scope is not unset:
            kwargs["entity_scope"] = entity_scope
        if guidance is not unset:
            kwargs["guidance"] = guidance
        if policy_scope is not unset:
            kwargs["policy_scope"] = policy_scope
        if priority is not unset:
            kwargs["priority"] = priority
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)

        self_.key = key
        self_.name = name
        self_.owner_id = owner_id
        self_.rule_ids = rule_ids
        self_.start_date = start_date
