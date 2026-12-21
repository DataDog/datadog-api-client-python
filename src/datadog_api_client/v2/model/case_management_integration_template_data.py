# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.case_management_integration_template_data_type import (
        CaseManagementIntegrationTemplateDataType,
    )


class CaseManagementIntegrationTemplateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.case_management_integration_template_data_type import (
            CaseManagementIntegrationTemplateDataType,
        )

        return {
            "id": (str,),
            "type": (CaseManagementIntegrationTemplateDataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: CaseManagementIntegrationTemplateDataType, **kwargs):
        """
        Data object representing a Work Management integration template.

        :param id: Unique identifier of the integration template.
        :type id: str

        :param type: Integration templates resource type.
        :type type: CaseManagementIntegrationTemplateDataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
