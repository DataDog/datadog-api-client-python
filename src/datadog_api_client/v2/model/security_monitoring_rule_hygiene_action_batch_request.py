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
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_data import (
        SecurityMonitoringRuleHygieneActionBatchRequestData,
    )


class SecurityMonitoringRuleHygieneActionBatchRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_request_data import (
            SecurityMonitoringRuleHygieneActionBatchRequestData,
        )

        return {
            "data": (SecurityMonitoringRuleHygieneActionBatchRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityMonitoringRuleHygieneActionBatchRequestData, **kwargs):
        """
        Request to record hygiene actions on a batch of rules.

        :param data: Data of the hygiene actions to record.
        :type data: SecurityMonitoringRuleHygieneActionBatchRequestData
        """
        super().__init__(kwargs)

        self_.data = data
