# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_monitors.v2.model.monitor_notification_rule_data import MonitorNotificationRuleData
    from datadog_api_client_monitors.v2.model.monitor_notification_rule_response_included_item import (
        MonitorNotificationRuleResponseIncludedItem,
    )
    from datadog_api_client_monitors.v2.model.user import User


class MonitorNotificationRuleListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_monitors.v2.model.monitor_notification_rule_data import MonitorNotificationRuleData
        from datadog_api_client_monitors.v2.model.monitor_notification_rule_response_included_item import (
            MonitorNotificationRuleResponseIncludedItem,
        )

        return {
            "data": ([MonitorNotificationRuleData],),
            "included": ([MonitorNotificationRuleResponseIncludedItem],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_,
        data: Union[List[MonitorNotificationRuleData], UnsetType] = unset,
        included: Union[List[Union[MonitorNotificationRuleResponseIncludedItem, User]], UnsetType] = unset,
        **kwargs,
    ):
        """
        Response for retrieving all monitor notification rules.

        :param data: A list of monitor notification rules.
        :type data: [MonitorNotificationRuleData], optional

        :param included: Array of objects related to the monitor notification rules.
        :type included: [MonitorNotificationRuleResponseIncludedItem], optional
        """
        if data is not unset:
            kwargs["data"] = data
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)
