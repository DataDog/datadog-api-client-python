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
    from datadog_api_client.v2.model.fleet_config_policy_v2_update_data import FleetConfigPolicyV2UpdateData


class FleetConfigPolicyV2UpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_update_data import FleetConfigPolicyV2UpdateData

        return {
            "data": (FleetConfigPolicyV2UpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FleetConfigPolicyV2UpdateData, **kwargs):
        """
        Request body to replace a configuration policy.

        :param data: Configuration policy payload for a replace request.
        :type data: FleetConfigPolicyV2UpdateData
        """
        super().__init__(kwargs)

        self_.data = data
