# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.case_priority import CasePriority


class CreateServiceNowTicketRequestDataAttributes(ModelNormal):
    validations = {
        "due_date": {},
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.case_priority import CasePriority

        return {
            "assignee_id": (str,),
            "description": (str,),
            "due_date": (str,),
            "priority": (CasePriority,),
            "title": (str,),
            "type_id": (UUID,),
        }

    attribute_map = {
        "assignee_id": "assignee_id",
        "description": "description",
        "due_date": "due_date",
        "priority": "priority",
        "title": "title",
        "type_id": "type_id",
    }

    def __init__(
        self_,
        assignee_id: Union[str, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        due_date: Union[str, UnsetType] = unset,
        priority: Union[CasePriority, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        type_id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of the ServiceNow ticket to create.

        :param assignee_id: Unique identifier of the Datadog user assigned to the case backing the ServiceNow ticket.
        :type assignee_id: str, optional

        :param description: Description of the ServiceNow ticket. If not provided, the description will be automatically generated.
        :type description: str, optional

        :param due_date: Due date of the case backing the ServiceNow ticket, in ``YYYY-MM-DD`` format. If not provided, the earliest due date of the findings is used, and the case has no due date when none of the findings has one.
        :type due_date: str, optional

        :param priority: Work item priority
        :type priority: CasePriority, optional

        :param title: Title of the ServiceNow ticket. If not provided, the title will be automatically generated.
        :type title: str, optional

        :param type_id: Unique identifier of the Work Management work item type of the case backing the ServiceNow ticket. If not provided, the work item type is Security case type ( ``00000000-0000-0000-0000-000000000003`` ).
        :type type_id: UUID, optional
        """
        if assignee_id is not unset:
            kwargs["assignee_id"] = assignee_id
        if description is not unset:
            kwargs["description"] = description
        if due_date is not unset:
            kwargs["due_date"] = due_date
        if priority is not unset:
            kwargs["priority"] = priority
        if title is not unset:
            kwargs["title"] = title
        if type_id is not unset:
            kwargs["type_id"] = type_id
        super().__init__(kwargs)
