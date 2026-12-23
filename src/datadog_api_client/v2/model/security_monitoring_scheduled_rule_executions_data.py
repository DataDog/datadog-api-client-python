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
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_executions_attributes import (
        SecurityMonitoringScheduledRuleExecutionsAttributes,
    )
    from datadog_api_client.v2.model.security_monitoring_scheduled_rule_executions_type import (
        SecurityMonitoringScheduledRuleExecutionsType,
    )


class SecurityMonitoringScheduledRuleExecutionsData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_executions_attributes import (
            SecurityMonitoringScheduledRuleExecutionsAttributes,
        )
        from datadog_api_client.v2.model.security_monitoring_scheduled_rule_executions_type import (
            SecurityMonitoringScheduledRuleExecutionsType,
        )

        return {
            "attributes": (SecurityMonitoringScheduledRuleExecutionsAttributes,),
            "id": (str,),
            "type": (SecurityMonitoringScheduledRuleExecutionsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringScheduledRuleExecutionsAttributes,
        id: str,
        type: SecurityMonitoringScheduledRuleExecutionsType,
        **kwargs,
    ):
        """
        The scheduled rule execution resource.

        :param attributes: Execution details for the scheduled rule.
        :type attributes: SecurityMonitoringScheduledRuleExecutionsAttributes

        :param id: The rule ID.
        :type id: str

        :param type: The scheduled rule executions resource type.
        :type type: SecurityMonitoringScheduledRuleExecutionsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
