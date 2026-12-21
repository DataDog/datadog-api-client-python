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
    from datadog_api_client.v2.model.case_management_integration_template_data import (
        CaseManagementIntegrationTemplateData,
    )


class CaseManagementIntegrationTemplate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.case_management_integration_template_data import (
            CaseManagementIntegrationTemplateData,
        )

        return {
            "data": (CaseManagementIntegrationTemplateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CaseManagementIntegrationTemplateData, **kwargs):
        """
        Work Management integration template.

        :param data: Data object representing a Work Management integration template.
        :type data: CaseManagementIntegrationTemplateData
        """
        super().__init__(kwargs)

        self_.data = data
