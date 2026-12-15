# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class MonitorNotificationRuleFilter(ModelComposed):
    def __init__(self, **kwargs):
        """
        Specifies the matching criteria for monitor notifications.

        :param tags: A list of tag key:value pairs (e.g. `team:product`). All tags must match (AND semantics).
        :type tags: [str]

        :param scope: A scope expression composed by key:value pairs (e.g. `service:foo`) with boolean operators (AND, OR, NOT) and parentheses for grouping.
        :type scope: str
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_monitors.v2.model.monitor_notification_rule_filter_tags import (
            MonitorNotificationRuleFilterTags,
        )
        from datadog_api_client_monitors.v2.model.monitor_notification_rule_filter_scope import (
            MonitorNotificationRuleFilterScope,
        )

        return {
            "oneOf": [
                MonitorNotificationRuleFilterTags,
                MonitorNotificationRuleFilterScope,
            ],
        }
