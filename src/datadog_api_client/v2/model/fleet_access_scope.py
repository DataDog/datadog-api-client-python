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
    from datadog_api_client.v2.model.fleet_access_scope_attributes import FleetAccessScopeAttributes
    from datadog_api_client.v2.model.fleet_access_scope_type import FleetAccessScopeType


class FleetAccessScope(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope_attributes import FleetAccessScopeAttributes
        from datadog_api_client.v2.model.fleet_access_scope_type import FleetAccessScopeType

        return {
            "attributes": (FleetAccessScopeAttributes,),
            "id": (UUID,),
            "type": (FleetAccessScopeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: FleetAccessScopeAttributes, id: UUID, type: FleetAccessScopeType, **kwargs):
        """
        An access scope.

        :param attributes: Attributes of an access scope.
        :type attributes: FleetAccessScopeAttributes

        :param id: The access scope ID.
        :type id: UUID

        :param type: The type of the access scope resource.
        :type type: FleetAccessScopeType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
