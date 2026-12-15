# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
    from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType


class CaseUpdateCustomAttribute(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.custom_attribute_value import CustomAttributeValue
        from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType

        return {
            "attributes": (CustomAttributeValue,),
            "type": (CaseResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: CustomAttributeValue, type: CaseResourceType, **kwargs):
        """
        Work item update custom attribute

        :param attributes: A typed value for a custom attribute on a specific work item.
        :type attributes: CustomAttributeValue

        :param type: JSON:API resource type for work items.
        :type type: CaseResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
