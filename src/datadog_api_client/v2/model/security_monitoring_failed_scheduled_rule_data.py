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
    from datadog_api_client.v2.model.security_monitoring_failed_scheduled_rule_attributes import (
        SecurityMonitoringFailedScheduledRuleAttributes,
    )
    from datadog_api_client.v2.model.security_monitoring_failed_scheduled_rule_type import (
        SecurityMonitoringFailedScheduledRuleType,
    )


class SecurityMonitoringFailedScheduledRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_failed_scheduled_rule_attributes import (
            SecurityMonitoringFailedScheduledRuleAttributes,
        )
        from datadog_api_client.v2.model.security_monitoring_failed_scheduled_rule_type import (
            SecurityMonitoringFailedScheduledRuleType,
        )

        return {
            "attributes": (SecurityMonitoringFailedScheduledRuleAttributes,),
            "id": (str,),
            "type": (SecurityMonitoringFailedScheduledRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringFailedScheduledRuleAttributes,
        id: str,
        type: SecurityMonitoringFailedScheduledRuleType,
        **kwargs,
    ):
        """
        A scheduled rule whose most recent execution failed.

        :param attributes: Details about the failing rule.
        :type attributes: SecurityMonitoringFailedScheduledRuleAttributes

        :param id: The rule ID.
        :type id: str

        :param type: The failing scheduled rule resource type.
        :type type: SecurityMonitoringFailedScheduledRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
