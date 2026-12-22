# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_access_scope_update_attributes import FleetAccessScopeUpdateAttributes
    from datadog_api_client.v2.model.fleet_access_scope_type import FleetAccessScopeType


class FleetAccessScopeUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope_update_attributes import FleetAccessScopeUpdateAttributes
        from datadog_api_client.v2.model.fleet_access_scope_type import FleetAccessScopeType

        return {
            "attributes": (FleetAccessScopeUpdateAttributes,),
            "id": (UUID,),
            "type": (FleetAccessScopeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: FleetAccessScopeUpdateAttributes,
        type: FleetAccessScopeType,
        id: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for updating an access scope.

        :param attributes: Attributes to update. Omitted attributes keep their current value.
        :type attributes: FleetAccessScopeUpdateAttributes

        :param id: The access scope ID. If provided, it must match the ID in the path.
        :type id: UUID, optional

        :param type: The type of the access scope resource.
        :type type: FleetAccessScopeType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
