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
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_create_attributes import (
        LLMObsCustomPricingRuleCreateAttributes,
    )
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType


class LLMObsCustomPricingRuleCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_create_attributes import (
            LLMObsCustomPricingRuleCreateAttributes,
        )
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType

        return {
            "attributes": (LLMObsCustomPricingRuleCreateAttributes,),
            "type": (LLMObsCustomPricingRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: LLMObsCustomPricingRuleCreateAttributes, type: LLMObsCustomPricingRuleType, **kwargs
    ):
        """
        Data object of a create custom pricing rule request.

        :param attributes: Attributes of a new custom pricing rule. Rate fields are in USD per 1M tokens ( ``*_mtok`` )
            or USD per 1,000 calls ( ``*_kcall`` ), between 0 and 5000. A rate left out isn't set by the rule,
            so spans fall back to the next matching rule or the public rate.
        :type attributes: LLMObsCustomPricingRuleCreateAttributes

        :param type: Resource type of a custom pricing rule.
        :type type: LLMObsCustomPricingRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
