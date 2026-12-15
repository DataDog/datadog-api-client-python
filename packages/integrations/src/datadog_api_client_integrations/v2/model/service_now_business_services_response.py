# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_integrations.v2.model.service_now_business_service_data import ServiceNowBusinessServiceData


class ServiceNowBusinessServicesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.service_now_business_service_data import (
            ServiceNowBusinessServiceData,
        )

        return {
            "data": ([ServiceNowBusinessServiceData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[ServiceNowBusinessServiceData], **kwargs):
        """
        Response containing ServiceNow business services

        :param data: Array of ServiceNow business service data objects
        :type data: [ServiceNowBusinessServiceData]
        """
        super().__init__(kwargs)

        self_.data = data
