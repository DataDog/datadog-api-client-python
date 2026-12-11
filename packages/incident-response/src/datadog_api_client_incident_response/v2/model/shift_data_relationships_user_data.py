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
    from datadog_api_client_incident_response.v2.model.shift_data_relationships_user_data_type import (
        ShiftDataRelationshipsUserDataType,
    )


class ShiftDataRelationshipsUserData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.shift_data_relationships_user_data_type import (
            ShiftDataRelationshipsUserDataType,
        )

        return {
            "id": (str,),
            "type": (ShiftDataRelationshipsUserDataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: ShiftDataRelationshipsUserDataType, **kwargs):
        """
        Represents a reference to the user assigned to this shift, containing the user's ID and resource type.

        :param id: Specifies the unique identifier of the user.
        :type id: str

        :param type: Indicates that the related resource is of type ``users``.
        :type type: ShiftDataRelationshipsUserDataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
