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
    from datadog_api_client_incident_response.v2.model.reroute_on_call_page_request_data import (
        RerouteOnCallPageRequestData,
    )


class RerouteOnCallPageRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.reroute_on_call_page_request_data import (
            RerouteOnCallPageRequestData,
        )

        return {
            "data": (RerouteOnCallPageRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: RerouteOnCallPageRequestData, **kwargs):
        """
        Full request to reroute an On-Call Page to a different team or user.

        :param data: The data for rerouting an On-Call Page, including attributes and resource type.
        :type data: RerouteOnCallPageRequestData
        """
        super().__init__(kwargs)

        self_.data = data
