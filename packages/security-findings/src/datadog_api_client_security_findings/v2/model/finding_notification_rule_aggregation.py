# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class FindingNotificationRuleAggregation(ModelNormal):
    validations = {
        "window": {
            "inclusive_maximum": 1209600000,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "window": (int,),
        }

    attribute_map = {
        "window": "window",
    }

    def __init__(self_, window: int, **kwargs):
        """
        How the rule groups notifications. When the window is not ``0`` , all new findings within the window are sent as one notification.

        :param window: The time window in milliseconds during which new findings are grouped into one notification. ``0`` sends one notification per new finding. Any other value must be between ``1800000`` (30 minutes) and ``1209600000`` (14 days), both bounds included; values between ``1`` and ``1799999`` are not supported. Must be ``0`` when the routing mode is ``dynamic``.
        :type window: int
        """
        super().__init__(kwargs)

        self_.window = window
