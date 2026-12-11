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
    from datadog_api_client_delivery_performance.v2.model.dora_list_failures_request_data import (
        DORAListFailuresRequestData,
    )


class DORAListFailuresRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_delivery_performance.v2.model.dora_list_failures_request_data import (
            DORAListFailuresRequestData,
        )

        return {
            "data": (DORAListFailuresRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: DORAListFailuresRequestData, **kwargs):
        """
        Request to get a list of incidents.

        :param data: The JSON:API data.
        :type data: DORAListFailuresRequestData
        """
        super().__init__(kwargs)

        self_.data = data
