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
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes


class TimelineCellContentCaseCreated(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes

        return {
            "assignee": (str,),
            "attributes": (CaseObjectAttributes,),
            "case_key": (str,),
            "notebook_id": (int,),
            "priority": (str,),
            "split_from_case_id": (str,),
            "split_reason": (str,),
            "status_name": (str,),
            "title": (str,),
            "type": (str,),
        }

    attribute_map = {
        "assignee": "assignee",
        "attributes": "attributes",
        "case_key": "case_key",
        "notebook_id": "notebook_id",
        "priority": "priority",
        "split_from_case_id": "split_from_case_id",
        "split_reason": "split_reason",
        "status_name": "status_name",
        "title": "title",
        "type": "type",
    }

    def __init__(
        self_,
        case_key: str,
        assignee: Union[str, UnsetType] = unset,
        attributes: Union[CaseObjectAttributes, UnsetType] = unset,
        notebook_id: Union[int, UnsetType] = unset,
        priority: Union[str, UnsetType] = unset,
        split_from_case_id: Union[str, UnsetType] = unset,
        split_reason: Union[str, UnsetType] = unset,
        status_name: Union[str, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The content of a ``CASE_CREATED`` timeline cell, with the initial fields of the work item.

        :param assignee: The UUID of the user the work item was assigned to at creation.
        :type assignee: str, optional

        :param attributes: Key-value pairs of work item attributes. Each key maps to an array of string values, used for flexible metadata such as labels or tags.
        :type attributes: CaseObjectAttributes, optional

        :param case_key: The key of the work item.
        :type case_key: str

        :param notebook_id: The ID of the investigation notebook linked at creation.
        :type notebook_id: int, optional

        :param priority: The priority of the work item at creation.
        :type priority: str, optional

        :param split_from_case_id: The ID of the work item this one was split from.
        :type split_from_case_id: str, optional

        :param split_reason: The reason the work item was split from another.
        :type split_reason: str, optional

        :param status_name: The status of the work item at creation.
        :type status_name: str, optional

        :param title: The title of the work item at creation.
        :type title: str, optional

        :param type: The work item type at creation.
        :type type: str, optional
        """
        if assignee is not unset:
            kwargs["assignee"] = assignee
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if notebook_id is not unset:
            kwargs["notebook_id"] = notebook_id
        if priority is not unset:
            kwargs["priority"] = priority
        if split_from_case_id is not unset:
            kwargs["split_from_case_id"] = split_from_case_id
        if split_reason is not unset:
            kwargs["split_reason"] = split_reason
        if status_name is not unset:
            kwargs["status_name"] = status_name
        if title is not unset:
            kwargs["title"] = title
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)

        self_.case_key = case_key
