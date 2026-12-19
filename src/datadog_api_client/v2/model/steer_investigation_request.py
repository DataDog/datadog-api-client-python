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
    from datadog_api_client.v2.model.steer_investigation_request_data import SteerInvestigationRequestData


class SteerInvestigationRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.steer_investigation_request_data import SteerInvestigationRequestData

        return {
            "data": (SteerInvestigationRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SteerInvestigationRequestData, **kwargs):
        """
        Request to send a steering message to a running investigation.

        :param data: Data for the steer investigation request.
        :type data: SteerInvestigationRequestData
        """
        super().__init__(kwargs)

        self_.data = data
