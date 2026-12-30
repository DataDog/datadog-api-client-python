# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsCustomPricingRuleStatus(ModelSimple):
    """
    Whether the rule still lines up with the public pricing catalog.
        `active` rules price matching spans. `unmatched` rules name a provider or model that is no
        longer in the catalog. The rule is kept, but no span resolves to it.
        `custom_model` rules don't depend on the catalog, so they are always `active`.

    :param value: Must be one of ["active", "unmatched"].
    :type value: str
    """

    allowed_values = {
        "active",
        "unmatched",
    }
    ACTIVE: ClassVar["LLMObsCustomPricingRuleStatus"]
    UNMATCHED: ClassVar["LLMObsCustomPricingRuleStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsCustomPricingRuleStatus.ACTIVE = LLMObsCustomPricingRuleStatus("active")
LLMObsCustomPricingRuleStatus.UNMATCHED = LLMObsCustomPricingRuleStatus("unmatched")
