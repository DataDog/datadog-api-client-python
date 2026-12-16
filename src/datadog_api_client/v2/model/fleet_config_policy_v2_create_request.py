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
    from datadog_api_client.v2.model.fleet_config_policy_v2_create_data import FleetConfigPolicyV2CreateData


class FleetConfigPolicyV2CreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_create_data import FleetConfigPolicyV2CreateData

        return {
            "data": (FleetConfigPolicyV2CreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FleetConfigPolicyV2CreateData, **kwargs):
        """
        Request body to create a configuration policy.

        :param data: Configuration policy payload for a create request.
        :type data: FleetConfigPolicyV2CreateData
        """
        super().__init__(kwargs)

        self_.data = data
