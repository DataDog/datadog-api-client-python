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
    from datadog_api_client.v2.model.configuration_policy_channel import ConfigurationPolicyChannel
    from datadog_api_client.v2.model.configuration_policy_urgency import ConfigurationPolicyUrgency


class ConfigurationPolicyScope(ModelNormal):
    validations = {
        "max_delay_minutes": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.configuration_policy_channel import ConfigurationPolicyChannel
        from datadog_api_client.v2.model.configuration_policy_urgency import ConfigurationPolicyUrgency

        return {
            "channel": (ConfigurationPolicyChannel,),
            "max_delay_minutes": (int,),
            "urgency": (ConfigurationPolicyUrgency,),
        }

    attribute_map = {
        "channel": "channel",
        "max_delay_minutes": "max_delay_minutes",
        "urgency": "urgency",
    }

    def __init__(
        self_,
        channel: ConfigurationPolicyChannel,
        max_delay_minutes: int,
        urgency: ConfigurationPolicyUrgency,
        **kwargs,
    ):
        """
        The notification requirement. A responder satisfies it with at least one notification rule for ``urgency`` that uses ``channel`` and notifies within ``max_delay_minutes``.

        :param channel: The notification channel a responder must use to satisfy the configuration policy. ``any`` accepts every channel.
        :type channel: ConfigurationPolicyChannel

        :param max_delay_minutes: The maximum delay, in minutes, before the responder is notified. ``0`` requires an immediate notification.
        :type max_delay_minutes: int

        :param urgency: The page urgency the configuration policy applies to.
        :type urgency: ConfigurationPolicyUrgency
        """
        super().__init__(kwargs)

        self_.channel = channel
        self_.max_delay_minutes = max_delay_minutes
        self_.urgency = urgency
