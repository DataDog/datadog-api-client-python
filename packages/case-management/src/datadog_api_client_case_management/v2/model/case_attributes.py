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
        from datadog_api_client_case_management.v2.model.case_priority import CasePriority
        from datadog_api_client_case_management.v2.model.service_now_ticket import ServiceNowTicket
        from datadog_api_client_case_management.v2.model.case_status import CaseStatus
        from datadog_api_client_case_management.v2.model.case_status_group import CaseStatusGroup
        from datadog_api_client_case_management.v2.model.case_type import CaseType

        return {
            "archived_at": (datetime, none_type),
            "attributes": (CaseObjectAttributes,),
            "closed_at": (datetime, none_type),
            "created_at": (datetime,),
            "custom_attributes": ({str: (CustomAttributeValue,)},),
            "description": (str,),
            "insights": ([CaseInsight],),
            "jira_issue": (JiraIssue,),
            "key": (str,),
            "modified_at": (datetime, none_type),
            "priority": (CasePriority,),
            "service_now_ticket": (ServiceNowTicket,),
            "status": (CaseStatus,),
            "status_group": (CaseStatusGroup,),
            "status_name": (str,),
            "title": (str,),
            "type": (CaseType,),
            "type_id": (str,),
        }

    attribute_map = {
        "archived_at": "archived_at",
        "attributes": "attributes",
        "closed_at": "closed_at",
        "created_at": "created_at",
        "custom_attributes": "custom_attributes",
        "description": "description",
        "insights": "insights",
        "jira_issue": "jira_issue",
        "key": "key",
        "modified_at": "modified_at",
        "priority": "priority",
        "service_now_ticket": "service_now_ticket",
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
        "modified_at",
        "service_now_ticket",
    }

    def __init__(
        self_,
        archived_at: Union[datetime, none_type, UnsetType] = unset,
        attributes: Union[CaseObjectAttributes, UnsetType] = unset,
        closed_at: Union[datetime, none_type, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        custom_attributes: Union[Dict[str, CustomAttributeValue], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        insights: Union[List[CaseInsight], UnsetType] = unset,
        jira_issue: Union[JiraIssue, none_type, UnsetType] = unset,
        key: Union[str, UnsetType] = unset,
        modified_at: Union[datetime, none_type, UnsetType] = unset,
        priority: Union[CasePriority, UnsetType] = unset,
        service_now_ticket: Union[ServiceNowTicket, none_type, UnsetType] = unset,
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

        :param attributes: Key-value pairs of work item attributes. Each key maps to an array of string values, used for flexible metadata such as labels or tags.
        :type attributes: CaseObjectAttributes, optional

        :param closed_at: Timestamp of when the work item was closed
        :type closed_at: datetime, none_type, optional

        :param created_at: Timestamp of when the work item was created
        :type created_at: datetime, optional

        :param custom_attributes: Work item custom attributes
        :type custom_attributes: {str: (CustomAttributeValue,)}, optional

        :param description: Description
        :type description: str, optional

        :param insights: Insights attached to the work item.
        :type insights: [CaseInsight], optional

        :param jira_issue: Jira issue attached to work item
        :type jira_issue: JiraIssue, none_type, optional

        :param key: Key
        :type key: str, optional

        :param modified_at: Timestamp of when the work item was last modified
        :type modified_at: datetime, none_type, optional

        :param priority: Work item priority
        :type priority: CasePriority, optional

        :param service_now_ticket: ServiceNow ticket attached to work item
        :type service_now_ticket: ServiceNowTicket, none_type, optional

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
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if closed_at is not unset:
            kwargs["closed_at"] = closed_at
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if custom_attributes is not unset:
            kwargs["custom_attributes"] = custom_attributes
        if description is not unset:
            kwargs["description"] = description
        if insights is not unset:
            kwargs["insights"] = insights
        if jira_issue is not unset:
            kwargs["jira_issue"] = jira_issue
        if key is not unset:
            kwargs["key"] = key
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if priority is not unset:
            kwargs["priority"] = priority
        if service_now_ticket is not unset:
            kwargs["service_now_ticket"] = service_now_ticket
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
