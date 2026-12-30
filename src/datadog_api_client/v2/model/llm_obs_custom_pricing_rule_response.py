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
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_data import LLMObsCustomPricingRuleData


class LLMObsCustomPricingRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_data import LLMObsCustomPricingRuleData

        return {
            "data": (LLMObsCustomPricingRuleData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsCustomPricingRuleData, **kwargs):
        """
        Response containing one custom pricing rule.

        :param data: A custom pricing rule.
        :type data: LLMObsCustomPricingRuleData
        """
        super().__init__(kwargs)

        self_.data = data
