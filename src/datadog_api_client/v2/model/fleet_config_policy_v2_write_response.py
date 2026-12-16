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
    from datadog_api_client.v2.model.fleet_config_policy_v2_write import FleetConfigPolicyV2Write


class FleetConfigPolicyV2WriteResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_write import FleetConfigPolicyV2Write

        return {
            "data": (FleetConfigPolicyV2Write,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FleetConfigPolicyV2Write, **kwargs):
        """
        Response containing the saved configuration policy without reconciliation state.

        :param data: Configuration policy resource returned after create or replace.
        :type data: FleetConfigPolicyV2Write
        """
        super().__init__(kwargs)

        self_.data = data
