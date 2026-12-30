# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsCustomPricingRuleKind(ModelSimple):
    """
    How the rule prices spans.
        `multiplier_for_model` scales the public rates of one catalog model.
        `multiplier_for_provider` scales the public rates of every catalog model from a provider.
        `custom_catalog_rates` overrides some or all public rates of a catalog model.
        `custom_model` prices a model that is not in the public catalog.

    :param value: Must be one of ["multiplier_for_model", "multiplier_for_provider", "custom_catalog_rates", "custom_model"].
    :type value: str
    """

    allowed_values = {
        "multiplier_for_model",
        "multiplier_for_provider",
        "custom_catalog_rates",
        "custom_model",
    }
    MULTIPLIER_FOR_MODEL: ClassVar["LLMObsCustomPricingRuleKind"]
    MULTIPLIER_FOR_PROVIDER: ClassVar["LLMObsCustomPricingRuleKind"]
    CUSTOM_CATALOG_RATES: ClassVar["LLMObsCustomPricingRuleKind"]
    CUSTOM_MODEL: ClassVar["LLMObsCustomPricingRuleKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsCustomPricingRuleKind.MULTIPLIER_FOR_MODEL = LLMObsCustomPricingRuleKind("multiplier_for_model")
LLMObsCustomPricingRuleKind.MULTIPLIER_FOR_PROVIDER = LLMObsCustomPricingRuleKind("multiplier_for_provider")
LLMObsCustomPricingRuleKind.CUSTOM_CATALOG_RATES = LLMObsCustomPricingRuleKind("custom_catalog_rates")
LLMObsCustomPricingRuleKind.CUSTOM_MODEL = LLMObsCustomPricingRuleKind("custom_model")
