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
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_create_data import LLMObsCustomPricingRuleCreateData


class LLMObsCustomPricingRuleCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_create_data import (
            LLMObsCustomPricingRuleCreateData,
        )

        return {
            "data": (LLMObsCustomPricingRuleCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: LLMObsCustomPricingRuleCreateData, **kwargs):
        """
        Request to create a custom pricing rule.

        :param data: Data object of a create custom pricing rule request.
        :type data: LLMObsCustomPricingRuleCreateData
        """
        super().__init__(kwargs)

        self_.data = data
