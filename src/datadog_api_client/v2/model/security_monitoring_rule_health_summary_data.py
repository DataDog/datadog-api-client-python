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
    from datadog_api_client.v2.model.security_monitoring_rule_health_summary_attributes import (
        SecurityMonitoringRuleHealthSummaryAttributes,
    )
    from datadog_api_client.v2.model.security_monitoring_rule_health_type import SecurityMonitoringRuleHealthType


class SecurityMonitoringRuleHealthSummaryData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_health_summary_attributes import (
            SecurityMonitoringRuleHealthSummaryAttributes,
        )
        from datadog_api_client.v2.model.security_monitoring_rule_health_type import SecurityMonitoringRuleHealthType

        return {
            "attributes": (SecurityMonitoringRuleHealthSummaryAttributes,),
            "id": (str,),
            "type": (SecurityMonitoringRuleHealthType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringRuleHealthSummaryAttributes,
        id: str,
        type: SecurityMonitoringRuleHealthType,
        **kwargs,
    ):
        """
        Health status of a rule.

        :param attributes: Attributes of the health status of a rule.
        :type attributes: SecurityMonitoringRuleHealthSummaryAttributes

        :param id: The ID of the rule health record.
        :type id: str

        :param type: The rule health resource type. The value is always ``rule_health``.
        :type type: SecurityMonitoringRuleHealthType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
