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
    from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_item import (
        SecurityMonitoringRuleHygieneActionBatchItem,
    )


class SecurityMonitoringRuleHygieneActionBatchRequestAttributes(ModelNormal):
    validations = {
        "actions": {
            "max_items": 500,
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_monitoring_rule_hygiene_action_batch_item import (
            SecurityMonitoringRuleHygieneActionBatchItem,
        )

        return {
            "actions": ([SecurityMonitoringRuleHygieneActionBatchItem],),
        }

    attribute_map = {
        "actions": "actions",
    }

    def __init__(self_, actions: List[SecurityMonitoringRuleHygieneActionBatchItem], **kwargs):
        """
        Attributes of the hygiene actions to record.

        :param actions: The hygiene actions to record, at most one per rule.
        :type actions: [SecurityMonitoringRuleHygieneActionBatchItem]
        """
        super().__init__(kwargs)

        self_.actions = actions
