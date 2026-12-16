# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_config_policy_v2 import FleetConfigPolicyV2
    from datadog_api_client.v2.model.fleet_config_policies_v2_response_meta import FleetConfigPoliciesV2ResponseMeta


class FleetConfigPoliciesV2Response(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2 import FleetConfigPolicyV2
        from datadog_api_client.v2.model.fleet_config_policies_v2_response_meta import FleetConfigPoliciesV2ResponseMeta

        return {
            "data": ([FleetConfigPolicyV2],),
            "meta": (FleetConfigPoliciesV2ResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[FleetConfigPolicyV2], meta: FleetConfigPoliciesV2ResponseMeta, **kwargs):
        """
        Response containing the organization's Fleet Automation configuration policies.

        :param data: Array of Fleet Automation configuration policies.
        :type data: [FleetConfigPolicyV2]

        :param meta: Metadata for the configuration policies list response.
        :type meta: FleetConfigPoliciesV2ResponseMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
