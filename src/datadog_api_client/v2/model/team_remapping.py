# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.team_remapping_attributes import TeamRemappingAttributes
    from datadog_api_client.v2.model.team_remapping_type import TeamRemappingType


class TeamRemapping(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.team_remapping_attributes import TeamRemappingAttributes
        from datadog_api_client.v2.model.team_remapping_type import TeamRemappingType

        return {
            "attributes": (TeamRemappingAttributes,),
            "id": (UUID,),
            "type": (TeamRemappingType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: TeamRemappingAttributes, id: UUID, type: TeamRemappingType, **kwargs):
        """
        A team handle remapping resource.

        :param attributes: Attributes of a team handle remapping.
        :type attributes: TeamRemappingAttributes

        :param id: UUID of the team remapping.
        :type id: UUID

        :param type: Team remapping resource type.
        :type type: TeamRemappingType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
