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
    from datadog_api_client_case_management.v2.model.case_update_title_attributes import CaseUpdateTitleAttributes
    from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType


class CaseUpdateTitle(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_update_title_attributes import CaseUpdateTitleAttributes
        from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType

        return {
            "attributes": (CaseUpdateTitleAttributes,),
            "type": (CaseResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: CaseUpdateTitleAttributes, type: CaseResourceType, **kwargs):
        """
        Work item update title

        :param attributes: Work item update title attributes
        :type attributes: CaseUpdateTitleAttributes

        :param type: JSON:API resource type for work items.
        :type type: CaseResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
