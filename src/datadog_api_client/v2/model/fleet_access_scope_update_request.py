# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_access_scope_update_data import FleetAccessScopeUpdateData


class FleetAccessScopeUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope_update_data import FleetAccessScopeUpdateData

        return {
            "data": (FleetAccessScopeUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FleetAccessScopeUpdateData, **kwargs):
        """
        Request to update an access scope.

        :param data: Data for updating an access scope.
        :type data: FleetAccessScopeUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
