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
    from datadog_api_client_case_management.v2.model.case_update_description_attributes import (
        CaseUpdateDescriptionAttributes,
    )
    from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType


class CaseUpdateDescription(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_update_description_attributes import (
            CaseUpdateDescriptionAttributes,
        )
        from datadog_api_client_case_management.v2.model.case_resource_type import CaseResourceType

        return {
            "attributes": (CaseUpdateDescriptionAttributes,),
            "type": (CaseResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: CaseUpdateDescriptionAttributes, type: CaseResourceType, **kwargs):
        """
        Work item update description

        :param attributes: Work item update description attributes
        :type attributes: CaseUpdateDescriptionAttributes

        :param type: JSON:API resource type for work items.
        :type type: CaseResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
