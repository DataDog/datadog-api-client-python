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
    from datadog_api_client.v2.model.security_monitoring_failed_scheduled_rule_data import (
        SecurityMonitoringFailedScheduledRuleData,
    )


class SecurityMonitoringFailedScheduledRulesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_failed_scheduled_rule_data import (
            SecurityMonitoringFailedScheduledRuleData,
        )

        return {
            "data": ([SecurityMonitoringFailedScheduledRuleData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[SecurityMonitoringFailedScheduledRuleData], **kwargs):
        """
        Enabled scheduled rules whose most recent execution failed.

        :param data: Failing rules, most recent failure first. Empty when no rules match.
        :type data: [SecurityMonitoringFailedScheduledRuleData]
        """
        super().__init__(kwargs)

        self_.data = data
