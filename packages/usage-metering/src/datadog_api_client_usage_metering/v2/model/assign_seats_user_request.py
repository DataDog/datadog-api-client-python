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
    from datadog_api_client_usage_metering.v2.model.assign_seats_user_request_data import AssignSeatsUserRequestData


class AssignSeatsUserRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.assign_seats_user_request_data import AssignSeatsUserRequestData

        return {
            "data": (AssignSeatsUserRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[AssignSeatsUserRequestData, UnsetType] = unset, **kwargs):
        """
        The request body for assigning seats to users for a product code.

        :param data: The request data object containing attributes for assigning seats to users.
        :type data: AssignSeatsUserRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
