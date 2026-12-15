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
    from datadog_api_client_usage_metering.v2.model.assign_seats_user_request_data_attributes import (
        AssignSeatsUserRequestDataAttributes,
    )
    from datadog_api_client_usage_metering.v2.model.seat_assignments_data_type import SeatAssignmentsDataType


class AssignSeatsUserRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.assign_seats_user_request_data_attributes import (
            AssignSeatsUserRequestDataAttributes,
        )
        from datadog_api_client_usage_metering.v2.model.seat_assignments_data_type import SeatAssignmentsDataType

        return {
            "attributes": (AssignSeatsUserRequestDataAttributes,),
            "id": (str,),
            "type": (SeatAssignmentsDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: AssignSeatsUserRequestDataAttributes,
        type: SeatAssignmentsDataType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The request data object containing attributes for assigning seats to users.

        :param attributes: Attributes specifying the product and users to whom seats will be assigned.
        :type attributes: AssignSeatsUserRequestDataAttributes

        :param id: The ID of the assign seats user request.
        :type id: str, optional

        :param type: Seat assignments resource type.
        :type type: SeatAssignmentsDataType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
