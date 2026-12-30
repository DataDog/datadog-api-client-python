# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsCustomPricingRuleType(ModelSimple):
    """
    Resource type of a custom pricing rule.

    :param value: If omitted defaults to "custom_pricing_rules". Must be one of ["custom_pricing_rules"].
    :type value: str
    """

    allowed_values = {
        "custom_pricing_rules",
    }
    CUSTOM_PRICING_RULES: ClassVar["LLMObsCustomPricingRuleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsCustomPricingRuleType.CUSTOM_PRICING_RULES = LLMObsCustomPricingRuleType("custom_pricing_rules")
