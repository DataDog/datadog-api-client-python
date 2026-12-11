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
    from datadog_api_client_incident_response.v2.model.incident_service_now_record_data_request import (
        IncidentServiceNowRecordDataRequest,
    )


class IncidentServiceNowRecordRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.incident_service_now_record_data_request import (
            IncidentServiceNowRecordDataRequest,
        )

        return {
            "data": (IncidentServiceNowRecordDataRequest,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IncidentServiceNowRecordDataRequest, **kwargs):
        """
        Request payload for creating a ServiceNow record for an incident.

        :param data: ServiceNow record data in a create request.
        :type data: IncidentServiceNowRecordDataRequest
        """
        super().__init__(kwargs)

        self_.data = data
