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
    from datadog_api_client_security_findings.v2.model.ticket_creation_target import TicketCreationTarget


class TicketCreationRuleAction(ModelNormal):
    validations = {
        "max_tickets_per_day": {
            "inclusive_maximum": 500,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.ticket_creation_target import TicketCreationTarget

        return {
            "assignee_id": (UUID,),
            "fields": (dict,),
            "max_tickets_per_day": (int,),
            "project_id": (UUID,),
            "target": (TicketCreationTarget,),
        }

    attribute_map = {
        "assignee_id": "assignee_id",
        "fields": "fields",
        "max_tickets_per_day": "max_tickets_per_day",
        "project_id": "project_id",
        "target": "target",
    }

    def __init__(
        self_,
        max_tickets_per_day: int,
        project_id: UUID,
        target: TicketCreationTarget,
        assignee_id: Union[UUID, UnsetType] = unset,
        fields: Union[dict, UnsetType] = unset,
        **kwargs,
    ):
        """
        The action to take when the ticket creation rule matches a finding.

        :param assignee_id: The UUID of the default assignee for created tickets.
        :type assignee_id: UUID, optional

        :param fields: Target-specific fields of the ticket to create.

            For ``target: jira`` , the custom fields of the Jira issue. For the list of available fields, see `Jira documentation <https://developer.atlassian.com/cloud/jira/platform/rest/v2/api-group-issues/#api-rest-api-2-issue-createmeta-projectidorkey-issuetypes-issuetypeid-get>`_.

            For ``target: linear`` , the optional keys ``linear_project_id`` (string, the identifier of the Linear project the issue is created in) and ``linear_label_ids`` (array of strings, the identifiers of the Linear labels applied to the issue).
        :type fields: dict, optional

        :param max_tickets_per_day: The maximum number of tickets the rule may create per day. If exceeded, one final ticket will be created, explaining the limit was hit and link back to the responsible rule.
        :type max_tickets_per_day: int

        :param project_id: The UUID of the Datadog Work Management (formerly Case Management) project.
        :type project_id: UUID

        :param target: The ticketing system to create tickets in. ``case_management`` is Datadog Work Management, formerly called Case Management.
        :type target: TicketCreationTarget
        """
        if assignee_id is not unset:
            kwargs["assignee_id"] = assignee_id
        if fields is not unset:
            kwargs["fields"] = fields
        super().__init__(kwargs)

        self_.max_tickets_per_day = max_tickets_per_day
        self_.project_id = project_id
        self_.target = target
