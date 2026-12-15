# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


class JiraIssueCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "fields": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "issue_type_id": (str,),
            "jira_account_id": (str,),
            "project_id": (str,),
            "template_id": (UUID,),
        }

    attribute_map = {
        "fields": "fields",
        "issue_type_id": "issue_type_id",
        "jira_account_id": "jira_account_id",
        "project_id": "project_id",
        "template_id": "template_id",
    }

    def __init__(
        self_,
        fields: Union[Dict[str, Any], UnsetType] = unset,
        issue_type_id: Union[str, UnsetType] = unset,
        jira_account_id: Union[str, UnsetType] = unset,
        project_id: Union[str, UnsetType] = unset,
        template_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Jira issue creation attributes. Either set ``template_id`` , or set ``jira_account_id`` , ``project_id`` , and ``issue_type_id``.

        :param fields: Additional Jira fields. When ``template_id`` is set, these fields override the fields the template fills in.
        :type fields: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param issue_type_id: Jira issue type ID. Required unless ``template_id`` is set. Ignored when ``template_id`` is set.
        :type issue_type_id: str, optional

        :param jira_account_id: Jira account ID. Required unless ``template_id`` is set. Ignored when ``template_id`` is set.
        :type jira_account_id: str, optional

        :param project_id: Jira project ID. Required unless ``template_id`` is set. Ignored when ``template_id`` is set.
        :type project_id: str, optional

        :param template_id: ID of the Jira integration template to create the issue from. The template supplies the Jira account, project, issue type, and fields. It must be a Jira template for cases, and the work item must be a case that doesn't already sync with another ticket.
        :type template_id: UUID, optional
        """
        if fields is not unset:
            kwargs["fields"] = fields
        if issue_type_id is not unset:
            kwargs["issue_type_id"] = issue_type_id
        if jira_account_id is not unset:
            kwargs["jira_account_id"] = jira_account_id
        if project_id is not unset:
            kwargs["project_id"] = project_id
        if template_id is not unset:
            kwargs["template_id"] = template_id
        super().__init__(kwargs)
