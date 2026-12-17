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
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_attributes import (
        SecurityMonitoringRuleHygieneActionBatchRequestAttributes,
    )
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_type import (
        SecurityMonitoringRuleHygieneActionBatchRequestType,
    )


class SecurityMonitoringRuleHygieneActionBatchRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_attributes import (
            SecurityMonitoringRuleHygieneActionBatchRequestAttributes,
        )
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_type import (
            SecurityMonitoringRuleHygieneActionBatchRequestType,
        )

        return {
            "attributes": (SecurityMonitoringRuleHygieneActionBatchRequestAttributes,),
            "type": (SecurityMonitoringRuleHygieneActionBatchRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityMonitoringRuleHygieneActionBatchRequestAttributes,
        type: SecurityMonitoringRuleHygieneActionBatchRequestType,
        **kwargs,
    ):
        """
        Data of the hygiene actions to record.

        :param attributes: Attributes of the hygiene actions to record.
        :type attributes: SecurityMonitoringRuleHygieneActionBatchRequestAttributes

        :param type: The batch hygiene action request resource type. The value is always ``batch_rule_hygiene_action_request``.
        :type type: SecurityMonitoringRuleHygieneActionBatchRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
