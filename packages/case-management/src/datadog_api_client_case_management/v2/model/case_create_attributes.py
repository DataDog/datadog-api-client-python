# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes
    from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
    from datadog_api_client_case_management.v2.model.case_insight import CaseInsight
    from datadog_api_client_case_management.v2.model.case_priority import CasePriority


class CaseCreateAttributes(ModelNormal):
    validations = {
        "insights": {
            "max_items": 500,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes
        from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
        from datadog_api_client_case_management.v2.model.case_insight import CaseInsight
        from datadog_api_client_case_management.v2.model.case_priority import CasePriority

        return {
            "attributes": (CaseObjectAttributes,),
            "custom_attributes": ({str: (CustomAttributeValue,)},),
            "description": (str,),
            "insights": ([CaseInsight],),
            "priority": (CasePriority,),
            "status_name": (str,),
            "title": (str,),
            "type_id": (str,),
        }

    attribute_map = {
        "attributes": "attributes",
        "custom_attributes": "custom_attributes",
        "description": "description",
        "insights": "insights",
        "priority": "priority",
        "status_name": "status_name",
        "title": "title",
        "type_id": "type_id",
    }

    def __init__(
        self_,
        title: str,
        type_id: str,
        attributes: Union[CaseObjectAttributes, UnsetType] = unset,
        custom_attributes: Union[Dict[str, CustomAttributeValue], UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        insights: Union[List[CaseInsight], UnsetType] = unset,
        priority: Union[CasePriority, UnsetType] = unset,
        status_name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Work item creation attributes

        :param attributes: Key-value pairs of work item attributes. Each key maps to an array of string values, used for flexible metadata such as labels or tags.
        :type attributes: CaseObjectAttributes, optional

        :param custom_attributes: Work item custom attributes
        :type custom_attributes: {str: (CustomAttributeValue,)}, optional

        :param description: Description
        :type description: str, optional

        :param insights: Insights attached to the work item when it is created.
        :type insights: [CaseInsight], optional

        :param priority: Work item priority
        :type priority: CasePriority, optional

        :param status_name: Status of the work item. Must be one of the existing statuses for the work item's type.
        :type status_name: str, optional

        :param title: Title
        :type title: str

        :param type_id: Work item type UUID. Use the project's ``default_work_type_id`` (from the project endpoints) when there is no preference.
        :type type_id: str
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if custom_attributes is not unset:
            kwargs["custom_attributes"] = custom_attributes
        if description is not unset:
            kwargs["description"] = description
        if insights is not unset:
            kwargs["insights"] = insights
        if priority is not unset:
            kwargs["priority"] = priority
        if status_name is not unset:
            kwargs["status_name"] = status_name
        super().__init__(kwargs)

        self_.title = title
        self_.type_id = type_id
