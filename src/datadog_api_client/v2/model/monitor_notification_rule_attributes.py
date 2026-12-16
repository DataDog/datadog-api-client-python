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
    from datadog_api_client.v2.model.monitor_notification_rule_bundle_config import MonitorNotificationRuleBundleConfig
    from datadog_api_client.v2.model.monitor_notification_rule_conditional_recipients import (
        MonitorNotificationRuleConditionalRecipients,
    )
    from datadog_api_client.v2.model.monitor_notification_rule_dynamic_recipients import (
        MonitorNotificationRuleDynamicRecipients,
    )
    from datadog_api_client.v2.model.monitor_notification_rule_filter import MonitorNotificationRuleFilter
    from datadog_api_client.v2.model.monitor_notification_rule_options import MonitorNotificationRuleOptions
    from datadog_api_client.v2.model.monitor_notification_rule_filter_tags import MonitorNotificationRuleFilterTags
    from datadog_api_client.v2.model.monitor_notification_rule_filter_scope import MonitorNotificationRuleFilterScope


class MonitorNotificationRuleAttributes(ModelNormal):
    validations = {
        "name": {
            "max_length": 1000,
            "min_length": 1,
        },
        "recipients": {
            "max_items": 20,
            "min_items": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.monitor_notification_rule_bundle_config import (
            MonitorNotificationRuleBundleConfig,
        )
        from datadog_api_client.v2.model.monitor_notification_rule_conditional_recipients import (
            MonitorNotificationRuleConditionalRecipients,
        )
        from datadog_api_client.v2.model.monitor_notification_rule_dynamic_recipients import (
            MonitorNotificationRuleDynamicRecipients,
        )
        from datadog_api_client.v2.model.monitor_notification_rule_filter import MonitorNotificationRuleFilter
        from datadog_api_client.v2.model.monitor_notification_rule_options import MonitorNotificationRuleOptions

        return {
            "bundle_config": (MonitorNotificationRuleBundleConfig,),
            "conditional_recipients": (MonitorNotificationRuleConditionalRecipients,),
            "dynamic_recipients": (MonitorNotificationRuleDynamicRecipients,),
            "filter": (MonitorNotificationRuleFilter,),
            "name": (str,),
            "recipients": ([str],),
            "rule_options": (MonitorNotificationRuleOptions,),
        }

    attribute_map = {
        "bundle_config": "bundle_config",
        "conditional_recipients": "conditional_recipients",
        "dynamic_recipients": "dynamic_recipients",
        "filter": "filter",
        "name": "name",
        "recipients": "recipients",
        "rule_options": "rule_options",
    }

    def __init__(
        self_,
        name: str,
        bundle_config: Union[MonitorNotificationRuleBundleConfig, UnsetType] = unset,
        conditional_recipients: Union[MonitorNotificationRuleConditionalRecipients, UnsetType] = unset,
        dynamic_recipients: Union[MonitorNotificationRuleDynamicRecipients, UnsetType] = unset,
        filter: Union[
            MonitorNotificationRuleFilter,
            MonitorNotificationRuleFilterTags,
            MonitorNotificationRuleFilterScope,
            UnsetType,
        ] = unset,
        recipients: Union[List[str], UnsetType] = unset,
        rule_options: Union[MonitorNotificationRuleOptions, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of the monitor notification rule.

        :param bundle_config: Use bundle config to enable alert bundling to reduce monitor signal noises. **Note** : This feature is in preview and is subject to change.
            If you have any feedback, contact `Datadog support <https://docs.datadoghq.com/help/>`_.
        :type bundle_config: MonitorNotificationRuleBundleConfig, optional

        :param conditional_recipients: Use conditional recipients to define different recipients for different situations. Cannot be used with ``recipients`` or ``dynamic_recipients``.
        :type conditional_recipients: MonitorNotificationRuleConditionalRecipients, optional

        :param dynamic_recipients: Use dynamic recipients to route notifications to the owners of the team or service
            tagged on the monitor alert, instead of a fixed list of recipients.
            Cannot be used with ``recipients`` or ``conditional_recipients`` , or with an enabled ``bundle_config``.
        :type dynamic_recipients: MonitorNotificationRuleDynamicRecipients, optional

        :param filter: Specifies the matching criteria for monitor notifications.
        :type filter: MonitorNotificationRuleFilter, optional

        :param name: The name of the monitor notification rule.
        :type name: str

        :param recipients: A list of recipients to notify. Uses the same format as the monitor ``message`` field. Must not start with an '@'. Cannot be used with ``conditional_recipients`` or ``dynamic_recipients``.
        :type recipients: [str], optional

        :param rule_options: Additional options for the monitor notification rule.
        :type rule_options: MonitorNotificationRuleOptions, optional
        """
        if bundle_config is not unset:
            kwargs["bundle_config"] = bundle_config
        if conditional_recipients is not unset:
            kwargs["conditional_recipients"] = conditional_recipients
        if dynamic_recipients is not unset:
            kwargs["dynamic_recipients"] = dynamic_recipients
        if filter is not unset:
            kwargs["filter"] = filter
        if recipients is not unset:
            kwargs["recipients"] = recipients
        if rule_options is not unset:
            kwargs["rule_options"] = rule_options
        super().__init__(kwargs)

        self_.name = name
