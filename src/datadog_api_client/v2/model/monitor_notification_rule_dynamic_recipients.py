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
    from datadog_api_client.v2.model.monitor_notification_rule_dynamic_recipients_channel_type import (
        MonitorNotificationRuleDynamicRecipientsChannelType,
    )
    from datadog_api_client.v2.model.monitor_notification_rule_dynamic_recipients_type import (
        MonitorNotificationRuleDynamicRecipientsType,
    )


class MonitorNotificationRuleDynamicRecipients(ModelNormal):
    validations = {
        "fallback_recipients": {
            "max_items": 20,
            "min_items": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.monitor_notification_rule_dynamic_recipients_channel_type import (
            MonitorNotificationRuleDynamicRecipientsChannelType,
        )
        from datadog_api_client.v2.model.monitor_notification_rule_dynamic_recipients_type import (
            MonitorNotificationRuleDynamicRecipientsType,
        )

        return {
            "channel_types": ([MonitorNotificationRuleDynamicRecipientsChannelType],),
            "fallback_recipients": ([str],),
            "type": (MonitorNotificationRuleDynamicRecipientsType,),
        }

    attribute_map = {
        "channel_types": "channel_types",
        "fallback_recipients": "fallback_recipients",
        "type": "type",
    }

    def __init__(
        self_,
        fallback_recipients: List[str],
        type: MonitorNotificationRuleDynamicRecipientsType,
        channel_types: Union[List[MonitorNotificationRuleDynamicRecipientsChannelType], UnsetType] = unset,
        **kwargs,
    ):
        """
        Use dynamic recipients to route notifications to the owners of the team or service
        tagged on the monitor alert, instead of a fixed list of recipients.
        Cannot be used with ``recipients`` or ``conditional_recipients`` , or with an enabled ``bundle_config``.

        :param channel_types: The notification channel types to route to. When omitted, notifications are routed to all channel types,
            including channel types set up later, and the response lists every channel type.
            Each channel type added to a rule must already be set up for the organization.
        :type channel_types: [MonitorNotificationRuleDynamicRecipientsChannelType], optional

        :param fallback_recipients: A list of recipients to notify. Uses the same format as the monitor ``message`` field. Must not start with an '@'. Cannot be used with ``conditional_recipients`` or ``dynamic_recipients``.
        :type fallback_recipients: [str]

        :param type: How owners are resolved: ``team`` routes to the teams in the alert's ``team`` tag,
            and ``service`` routes to the owners of the service in the alert's ``service`` tag.
        :type type: MonitorNotificationRuleDynamicRecipientsType
        """
        if channel_types is not unset:
            kwargs["channel_types"] = channel_types
        super().__init__(kwargs)

        self_.fallback_recipients = fallback_recipients
        self_.type = type
