# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.time_restriction import TimeRestriction


class RoutingRuleEscalationPolicyActionSupportHours(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.time_restriction import TimeRestriction

        return {
            "restrictions": ([TimeRestriction],),
            "time_zone": (str,),
        }

    attribute_map = {
        "restrictions": "restrictions",
        "time_zone": "time_zone",
    }

    def __init__(self_, time_zone: str, restrictions: Union[List[TimeRestriction], UnsetType] = unset, **kwargs):
        """
        Support hours during which this routing action can execute its escalation policy. Outside these windows, policy execution is held until the next window unless a user releases it earlier. Other routing actions can run immediately. The policy is not skipped in favor of a later rule. Windows use local days and times in ``time_zone`` , not UTC. This is mutually exclusive with the top-level ``time_restriction`` field on the routing rule.

        :param restrictions: The list of support hours time windows.
        :type restrictions: [TimeRestriction], optional

        :param time_zone: The IANA time zone in which the support-hours days and times are expressed, for example ``America/New_York``. Convert the timestamp to this zone before comparing it with a window.
        :type time_zone: str
        """
        if restrictions is not unset:
            kwargs["restrictions"] = restrictions
        super().__init__(kwargs)

        self_.time_zone = time_zone
