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
    from datadog_api_client.v2.model.security_monitoring_rule_health_summary_data import (
        SecurityMonitoringRuleHealthSummaryData,
    )


class SecurityMonitoringRuleHealthListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_health_summary_data import (
            SecurityMonitoringRuleHealthSummaryData,
        )

        return {
            "data": ([SecurityMonitoringRuleHealthSummaryData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[SecurityMonitoringRuleHealthSummaryData], **kwargs):
        """
        Response containing the health status of rules.

        :param data: The health status of each rule.
        :type data: [SecurityMonitoringRuleHealthSummaryData]
        """
        super().__init__(kwargs)

        self_.data = data
