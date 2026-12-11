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
    from datadog_api_client_case_management.v2.model.case_insights_attributes import CaseInsightsAttributes
    from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType


class CaseInsightsData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_insights_attributes import CaseInsightsAttributes
        from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType

        return {
            "attributes": (CaseInsightsAttributes,),
            "type": (CaseResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: CaseInsightsAttributes, type: CaseResourceType, **kwargs):
        """
        Data object containing the insights to add or remove.

        :param attributes: Attributes for adding or removing insights from a work item.
        :type attributes: CaseInsightsAttributes

        :param type: JSON:API resource type for work items.
        :type type: CaseResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
