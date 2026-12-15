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
    from datadog_api_client_usage_metering.v2.model.unassign_seats_user_request_data import UnassignSeatsUserRequestData


class UnassignSeatsUserRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.unassign_seats_user_request_data import (
            UnassignSeatsUserRequestData,
        )

        return {
            "data": (UnassignSeatsUserRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[UnassignSeatsUserRequestData, UnsetType] = unset, **kwargs):
        """
        The request body for unassigning seats from users for a product code.

        :param data: The request data object containing attributes for unassigning seats from users.
        :type data: UnassignSeatsUserRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
