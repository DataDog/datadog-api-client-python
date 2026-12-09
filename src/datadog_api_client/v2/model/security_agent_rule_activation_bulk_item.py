# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentRuleActivationBulkItem(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "enabled": (bool,),
            "rule_id": (str,),
        }

    attribute_map = {
        "enabled": "enabled",
        "rule_id": "rule_id",
    }

    def __init__(self_, enabled: bool, rule_id: str, **kwargs):
        """
        A single rule activation entry in a bulk update request.

        :param enabled: Whether to enable Bits Security Analyst investigations for this detection rule.
        :type enabled: bool

        :param rule_id: The Cloud SIEM detection rule ID.
        :type rule_id: str
        """
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.rule_id = rule_id
