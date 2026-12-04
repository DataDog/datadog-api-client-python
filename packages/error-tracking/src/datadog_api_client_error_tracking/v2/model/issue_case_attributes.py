# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.issue_case_insight import IssueCaseInsight
    from datadog_api_client_error_tracking.v2.model.issue_case_jira_issue import IssueCaseJiraIssue
    from datadog_api_client_error_tracking.v2.model.issue_case_linear_issue import IssueCaseLinearIssue
    from datadog_api_client_error_tracking.v2.model.case_priority import CasePriority
    from datadog_api_client_error_tracking.v2.model.case_status import CaseStatus
    from datadog_api_client_error_tracking.v2.model.case_status_group import CaseStatusGroup


class IssueCaseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_case_insight import IssueCaseInsight
        from datadog_api_client_error_tracking.v2.model.issue_case_jira_issue import IssueCaseJiraIssue
        from datadog_api_client_error_tracking.v2.model.issue_case_linear_issue import IssueCaseLinearIssue
        from datadog_api_client_error_tracking.v2.model.case_priority import CasePriority
        from datadog_api_client_error_tracking.v2.model.case_status import CaseStatus
        from datadog_api_client_error_tracking.v2.model.case_status_group import CaseStatusGroup

        return {
            "archived_at": (datetime,),
            "closed_at": (datetime,),
            "created_at": (datetime,),
            "creation_source": (str,),
            "description": (str,),
            "due_date": (str,),
            "insights": ([IssueCaseInsight],),
            "jira_issue": (IssueCaseJiraIssue,),
            "key": (str,),
            "linear_issue": (IssueCaseLinearIssue,),
            "modified_at": (datetime,),
            "priority": (CasePriority,),
            "status": (CaseStatus,),
            "status_group": (CaseStatusGroup,),
            "status_name": (str,),
            "title": (str,),
            "type": (str,),
        }

    attribute_map = {
        "archived_at": "archived_at",
        "closed_at": "closed_at",
        "created_at": "created_at",
        "creation_source": "creation_source",
        "description": "description",
        "due_date": "due_date",
        "insights": "insights",
        "jira_issue": "jira_issue",
        "key": "key",
        "linear_issue": "linear_issue",
        "modified_at": "modified_at",
        "priority": "priority",
        "status": "status",
        "status_group": "status_group",
        "status_name": "status_name",
        "title": "title",
        "type": "type",
    }

    def __init__(
        self_,
        archived_at: Union[datetime, UnsetType] = unset,
        closed_at: Union[datetime, UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        creation_source: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        due_date: Union[str, UnsetType] = unset,
        insights: Union[List[IssueCaseInsight], UnsetType] = unset,
        jira_issue: Union[IssueCaseJiraIssue, UnsetType] = unset,
        key: Union[str, UnsetType] = unset,
        linear_issue: Union[IssueCaseLinearIssue, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        priority: Union[CasePriority, UnsetType] = unset,
        status: Union[CaseStatus, UnsetType] = unset,
        status_group: Union[CaseStatusGroup, UnsetType] = unset,
        status_name: Union[str, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Object containing the information of a case.

        :param archived_at: Timestamp of when the case was archived.
        :type archived_at: datetime, optional

        :param closed_at: Timestamp of when the case was closed.
        :type closed_at: datetime, optional

        :param created_at: Timestamp of when the case was created.
        :type created_at: datetime, optional

        :param creation_source: Source of the case creation.
        :type creation_source: str, optional

        :param description: Description of the case.
        :type description: str, optional

        :param due_date: Due date of the case.
        :type due_date: str, optional

        :param insights: Insights of the case.
        :type insights: [IssueCaseInsight], optional

        :param jira_issue: Jira issue of the case.
        :type jira_issue: IssueCaseJiraIssue, optional

        :param key: Key of the case.
        :type key: str, optional

        :param linear_issue: Linear issue of the case.
        :type linear_issue: IssueCaseLinearIssue, optional

        :param modified_at: Timestamp of when the case was last modified.
        :type modified_at: datetime, optional

        :param priority: Work item priority
        :type priority: CasePriority, optional

        :param status: Deprecated way of representing the work item status, which only supports OPEN, IN_PROGRESS, and CLOSED statuses. Use ``status_name`` instead. **Deprecated**.
        :type status: CaseStatus, optional

        :param status_group: Status group of the work item.
        :type status_group: CaseStatusGroup, optional

        :param status_name: Status of the work item. Must be one of the existing statuses for the work item's type.
        :type status_name: str, optional

        :param title: Title of the case.
        :type title: str, optional

        :param type: Type of the case.
        :type type: str, optional
        """
        if archived_at is not unset:
            kwargs["archived_at"] = archived_at
        if closed_at is not unset:
            kwargs["closed_at"] = closed_at
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if creation_source is not unset:
            kwargs["creation_source"] = creation_source
        if description is not unset:
            kwargs["description"] = description
        if due_date is not unset:
            kwargs["due_date"] = due_date
        if insights is not unset:
            kwargs["insights"] = insights
        if jira_issue is not unset:
            kwargs["jira_issue"] = jira_issue
        if key is not unset:
            kwargs["key"] = key
        if linear_issue is not unset:
            kwargs["linear_issue"] = linear_issue
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if priority is not unset:
            kwargs["priority"] = priority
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
        super().__init__(kwargs)
