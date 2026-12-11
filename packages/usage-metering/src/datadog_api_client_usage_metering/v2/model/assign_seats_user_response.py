# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_usage_metering.v2.model.assign_seats_user_response_data import AssignSeatsUserResponseData


class AssignSeatsUserResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.assign_seats_user_response_data import (
            AssignSeatsUserResponseData,
        )

        return {
            "data": (AssignSeatsUserResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[AssignSeatsUserResponseData, UnsetType] = unset, **kwargs):
        """
        The response body returned after successfully assigning seats to users.

        :param data: The response data object containing attributes of the seat assignment result.
        :type data: AssignSeatsUserResponseData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
