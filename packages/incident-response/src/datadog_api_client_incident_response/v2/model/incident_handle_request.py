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
    from datadog_api_client_incident_response.v2.model.incident_handle_data_request import IncidentHandleDataRequest


class IncidentHandleRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.incident_handle_data_request import IncidentHandleDataRequest

        return {
            "data": (IncidentHandleDataRequest,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IncidentHandleDataRequest, **kwargs):
        """
        Request payload for creating or updating a global incident handle.

        :param data: Data object representing an incident handle in a create or update request.
        :type data: IncidentHandleDataRequest
        """
        super().__init__(kwargs)

        self_.data = data
