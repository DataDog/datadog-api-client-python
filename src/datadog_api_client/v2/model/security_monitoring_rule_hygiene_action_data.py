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
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_attributes import (
        SecurityMonitoringRuleHygieneActionAttributes,
    )
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_resource_type import (
        SecurityMonitoringRuleHygieneActionResourceType,
    )


class SecurityMonitoringRuleHygieneActionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_attributes import (
            SecurityMonitoringRuleHygieneActionAttributes,
        )
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_resource_type import (
            SecurityMonitoringRuleHygieneActionResourceType,
        )

        return {
            "attributes": (SecurityMonitoringRuleHygieneActionAttributes,),
            "id": (str,),
            "type": (SecurityMonitoringRuleHygieneActionResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringRuleHygieneActionAttributes,
        id: str,
        type: SecurityMonitoringRuleHygieneActionResourceType,
        **kwargs,
    ):
        """
        Hygiene action of a rule.

        :param attributes: Attributes of the hygiene action of a rule.
        :type attributes: SecurityMonitoringRuleHygieneActionAttributes

        :param id: The ID of the detection rule.
        :type id: str

        :param type: The rule hygiene action resource type. The value is always ``rule_hygiene_action``.
        :type type: SecurityMonitoringRuleHygieneActionResourceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
