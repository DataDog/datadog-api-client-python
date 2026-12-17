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
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_data import (
        SecurityMonitoringRuleHygieneActionData,
    )


class SecurityMonitoringRuleHygieneActionResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_data import (
            SecurityMonitoringRuleHygieneActionData,
        )

        return {
            "data": (SecurityMonitoringRuleHygieneActionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityMonitoringRuleHygieneActionData, **kwargs):
        """
        Response containing the hygiene action of a rule.

        :param data: Hygiene action of a rule.
        :type data: SecurityMonitoringRuleHygieneActionData
        """
        super().__init__(kwargs)

        self_.data = data
