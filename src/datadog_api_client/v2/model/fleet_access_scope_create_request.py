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
    from datadog_api_client.v2.model.fleet_access_scope_create_data import FleetAccessScopeCreateData


class FleetAccessScopeCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope_create_data import FleetAccessScopeCreateData

        return {
            "data": (FleetAccessScopeCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FleetAccessScopeCreateData, **kwargs):
        """
        Request to create an access scope.

        :param data: Data for creating an access scope.
        :type data: FleetAccessScopeCreateData
        """
        super().__init__(kwargs)

        self_.data = data
