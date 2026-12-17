# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityMonitoringRuleHealthBatchGetRequestAttributes(ModelNormal):
    validations = {
        "rule_ids": {
            "max_items": 500,
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "rule_ids": ([str],),
        }

    attribute_map = {
        "rule_ids": "ruleIds",
    }

    def __init__(self_, rule_ids: List[str], **kwargs):
        """
        Attributes of the batch rule health request.

        :param rule_ids: The IDs of the detection rules to get the health status of.
        :type rule_ids: [str]
        """
        super().__init__(kwargs)

        self_.rule_ids = rule_ids
