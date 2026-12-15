# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes
    from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
    from datadog_api_client_case_management.v2.model.case_insight import CaseInsight
    from datadog_api_client_case_management.v2.model.jira_issue import JiraIssue
    from datadog_api_client_case_management.v2.model.linear_issue import LinearIssue
    from datadog_api_client_case_management.v2.model.case_priority import CasePriority
    from datadog_api_client_case_management.v2.model.service_now_ticket import ServiceNowTicket
    from datadog_api_client_case_management.v2.model.case_status import CaseStatus
    from datadog_api_client_case_management.v2.model.case_status_group import CaseStatusGroup
    from datadog_api_client_case_management.v2.model.case_type import CaseType


class CaseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes
        from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
        from datadog_api_client_case_management.v2.model.case_insight import CaseInsight
        from datadog_api_client_case_management.v2.model.jira_issue import JiraIssue
        from datadog_api_client_case_management.v2.model.linear_issue import LinearIssue
        from datadog_api_client_case_management.v2.model.case_priority import CasePriority
        from datadog_api_client_case_management.v2.model.service_now_ticket import ServiceNowTicket
        from datadog_api_client_case_management.v2.model.case_status import CaseStatus
        from datadog_api_client_case_management.v2.model.case_status_group import CaseStatusGroup
        from datadog_api_client_case_management.v2.model.case_type import CaseType

        return {
            "archived_at": (datetime, none_type),
            "assigned_agent_id": (str,),
            "attributes": (CaseObjectAttributes,),
            "closed_at": (datetime, none_type),
            "created_at": (datetime,),
            "creation_source": (str,),
            "custom_attributes": ({str: (CustomAttributeValue,)},),
            "description": (str,),
            "due_date": (str,),
            "incident_id": (str,),
            "insights": ([CaseInsight],),
            "jira_issue": (JiraIssue,),
            "key": (str,),
            "linear_issue": (LinearIssue,),
            "merge_status": (str,),
            "modified_at": (datetime, none_type),
            "priority": (CasePriority,),
            "public_id": (str,),
            "security_resolved_reason": (str,),
            "service_now_ticket": (ServiceNowTicket,),
            "servicenow_ticket": (ServiceNowTicket,),
            "status": (CaseStatus,),
            "status_group": (CaseStatusGroup,),
            "status_name": (str,),
            "title": (str,),
            "type": (CaseType,),
            "type_id": (str,),
        }

    attribute_map = {
        "archived_at": "archived_at",
        "assigned_agent_id": "assigned_agent_id",
        "attributes": "attributes",
        "closed_at": "closed_at",
        "created_at": "created_at",
        "creation_source": "creation_source",
        "custom_attributes": "custom_attributes",
        "description": "description",
        "due_date": "due_date",
        "incident_id": "incident_id",
        "insights": "insights",
        "jira_issue": "jira_issue",
        "key": "key",
        "linear_issue": "linear_issue",
        "merge_status": "merge_status",
        "modified_at": "modified_at",
        "priority": "priority",
        "public_id": "public_id",
        "security_resolved_reason": "security_resolved_reason",
        "service_now_ticket": "service_now_ticket",
        "servicenow_ticket": "servicenow_ticket",
        "status": "status",
        "status_group": "status_group",
        "status_name": "status_name",
        "title": "title",
        "type": "type",
        "type_id": "type_id",
    }
    read_only_vars = {
        "archived_at",
        "closed_at",
        "created_at",
        "jira_issue",
        "linear_issue",
        "modified_at",
        "service_now_ticket",
        "servicenow_ticket",
    }

    def __init__(
        self_,
        archived_at: Union[datetime, none_type, UnsetType] = unset,
        assigned_agent_id: Union[str, UnsetType] = unset,
        attributes: Union[CaseObjectAttributes, UnsetType] = unset,
        closed_at: Union[datetime, none_type, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        creation_source: Union[str, UnsetType] = unset,
        custom_attributes: Union[Dict[str, CustomAttributeValue], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        due_date: Union[str, UnsetType] = unset,
        incident_id: Union[str, UnsetType] = unset,
        insights: Union[List[CaseInsight], UnsetType] = unset,
        jira_issue: Union[JiraIssue, none_type, UnsetType] = unset,
        key: Union[str, UnsetType] = unset,
        linear_issue: Union[LinearIssue, none_type, UnsetType] = unset,
        merge_status: Union[str, UnsetType] = unset,
        modified_at: Union[datetime, none_type, UnsetType] = unset,
        priority: Union[CasePriority, UnsetType] = unset,
        public_id: Union[str, UnsetType] = unset,
        security_resolved_reason: Union[str, UnsetType] = unset,
        service_now_ticket: Union[ServiceNowTicket, none_type, UnsetType] = unset,
        servicenow_ticket: Union[ServiceNowTicket, none_type, UnsetType] = unset,
        status: Union[CaseStatus, UnsetType] = unset,
        status_group: Union[CaseStatusGroup, UnsetType] = unset,
        status_name: Union[str, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        type: Union[CaseType, UnsetType] = unset,
        type_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Work item resource attributes

        :param archived_at: Timestamp of when the work item was archived
        :type archived_at: datetime, none_type, optional

        :param assigned_agent_id: Identifier of the agent assigned to the work item. Omitted when no agent is assigned.
        :type assigned_agent_id: str, optional

        :param attributes: Key-value pairs of work item attributes. Each key maps to an array of string values, used for flexible metadata such as labels or tags.
        :type attributes: CaseObjectAttributes, optional

        :param closed_at: Timestamp of when the work item was closed
        :type closed_at: datetime, none_type, optional

        :param created_at: Timestamp of when the work item was created
        :type created_at: datetime, optional

        :param creation_source: How the work item was created, for example ``MANUAL`` or ``MCP_DATADOG``.
        :type creation_source: str, optional

        :param custom_attributes: Work item custom attributes
        :type custom_attributes: {str: (CustomAttributeValue,)}, optional

        :param description: Description
        :type description: str, optional

        :param due_date: Due date of the work item in ``YYYY-MM-DD`` format. Omitted when no due date is set.
        :type due_date: str, optional

        :param incident_id: Identifier of the incident linked to the work item. Omitted when no incident is linked.
        :type incident_id: str, optional

        :param insights: Insights attached to the work item.
        :type insights: [CaseInsight], optional

        :param jira_issue: Jira issue attached to work item
        :type jira_issue: JiraIssue, none_type, optional

        :param key: Key
        :type key: str, optional

        :param linear_issue: Linear issue attached to work item.
        :type linear_issue: LinearIssue, none_type, optional

        :param merge_status: Merge status of the work item, for example ``NOT_MERGED``.
        :type merge_status: str, optional

        :param modified_at: Timestamp of when the work item was last modified
        :type modified_at: datetime, none_type, optional

        :param priority: Work item priority
        :type priority: CasePriority, optional

        :param public_id: Deprecated numeric identifier of the work item, as a string.
        :type public_id: str, optional

        :param security_resolved_reason: Reason a security work item was resolved. Only returned for security work items that have a resolution reason.
        :type security_resolved_reason: str, optional

        :param service_now_ticket: ServiceNow ticket attached to work item
        :type service_now_ticket: ServiceNowTicket, none_type, optional

        :param servicenow_ticket: ServiceNow ticket attached to work item
        :type servicenow_ticket: ServiceNowTicket, none_type, optional

        :param status: Deprecated way of representing the work item status, which only supports OPEN, IN_PROGRESS, and CLOSED statuses. Use ``status_name`` instead. **Deprecated**.
        :type status: CaseStatus, optional

        :param status_group: Status group of the work item.
        :type status_group: CaseStatusGroup, optional

        :param status_name: Status of the work item. Must be one of the existing statuses for the work item's type.
        :type status_name: str, optional

        :param title: Title
        :type title: str, optional

        :param type: Work item type **Deprecated**.
        :type type: CaseType, optional

        :param type_id: Work item type UUID
        :type type_id: str, optional
        """
        if archived_at is not unset:
            kwargs["archived_at"] = archived_at
        if assigned_agent_id is not unset:
            kwargs["assigned_agent_id"] = assigned_agent_id
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if closed_at is not unset:
            kwargs["closed_at"] = closed_at
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source
        if custom_attributes is not unset:
            kwargs["custom_attributes"] = custom_attributes
        if description is not unset:
            kwargs["description"] = description
        if due_date is not unset:
            kwargs["due_date"] = due_date
        if incident_id is not unset:
            kwargs["incident_id"] = incident_id
        if insights is not unset:
            kwargs["insights"] = insights
        if jira_issue is not unset:
            kwargs["jira_issue"] = jira_issue
        if key is not unset:
            kwargs["key"] = key
        if linear_issue is not unset:
            kwargs["linear_issue"] = linear_issue
        if merge_status is not unset:
            kwargs["merge_status"] = merge_status
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if priority is not unset:
            kwargs["priority"] = priority
        if public_id is not unset:
            kwargs["public_id"] = public_id
        if security_resolved_reason is not unset:
            kwargs["security_resolved_reason"] = security_resolved_reason
        if service_now_ticket is not unset:
            kwargs["service_now_ticket"] = service_now_ticket
        if servicenow_ticket is not unset:
            kwargs["servicenow_ticket"] = servicenow_ticket
        if status is not unset:
            kwargs["status"] = status
        if status_group is not unset:
            kwargs["status_group"] = status_group
        if status_name is not unset:
            kwargs["status_name"] = status_name
        if title is not unset:
            kwargs["title"] = title
        if type is not unset:
            kwargs["type"] = type
        if type_id is not unset:
            kwargs["type_id"] = type_id
        super().__init__(kwargs)
