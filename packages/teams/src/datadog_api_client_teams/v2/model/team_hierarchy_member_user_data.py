# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_teams.v2.model.users_type import UsersType


class TeamHierarchyMemberUserData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_teams.v2.model.users_type import UsersType

        return {
            "id": (UUID,),
            "type": (UsersType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: UUID, type: UsersType, **kwargs):
        """
        User resource identifier.

        :param id: UUID of the user.
        :type id: UUID

        :param type: Users resource type.
        :type type: UsersType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
