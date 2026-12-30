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
    from datadog_api_client.v2.model.on_call_notification_rule_category import OnCallNotificationRuleCategory
    from datadog_api_client.v2.model.configuration_policy_validation_channel_type import (
        ConfigurationPolicyValidationChannelType,
    )


class ConfigurationPolicyValidationNotificationRule(ModelNormal):
    validations = {
        "delay_minutes": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.on_call_notification_rule_category import OnCallNotificationRuleCategory
        from datadog_api_client.v2.model.configuration_policy_validation_channel_type import (
            ConfigurationPolicyValidationChannelType,
        )

        return {
            "category": (OnCallNotificationRuleCategory,),
            "channel_type": (ConfigurationPolicyValidationChannelType,),
            "delay_minutes": (int,),
        }

    attribute_map = {
        "category": "category",
        "channel_type": "channel_type",
        "delay_minutes": "delay_minutes",
    }

    def __init__(
        self_,
        category: OnCallNotificationRuleCategory,
        channel_type: ConfigurationPolicyValidationChannelType,
        delay_minutes: int,
        **kwargs,
    ):
        """
        The notification rule being created or updated, using the fields of the notification rules API.

        :param category: Specifies the category a notification rule will apply to
        :type category: OnCallNotificationRuleCategory

        :param channel_type: The channel type of the notification rule being validated.
        :type channel_type: ConfigurationPolicyValidationChannelType

        :param delay_minutes: Minutes before the notification is sent.
        :type delay_minutes: int
        """
        super().__init__(kwargs)

        self_.category = category
        self_.channel_type = channel_type
        self_.delay_minutes = delay_minutes
