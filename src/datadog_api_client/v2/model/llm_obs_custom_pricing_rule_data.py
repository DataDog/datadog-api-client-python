# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_attributes import LLMObsCustomPricingRuleAttributes
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType


class LLMObsCustomPricingRuleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_attributes import LLMObsCustomPricingRuleAttributes
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType

        return {
            "attributes": (LLMObsCustomPricingRuleAttributes,),
            "id": (UUID,),
            "type": (LLMObsCustomPricingRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: LLMObsCustomPricingRuleAttributes, id: UUID, type: LLMObsCustomPricingRuleType, **kwargs
    ):
        """
        A custom pricing rule.

        :param attributes: Attributes of a stored custom pricing rule. A rate that is ``null`` isn't set by the rule,
            so spans fall back to the next matching rule or the public rate.
        :type attributes: LLMObsCustomPricingRuleAttributes

        :param id: The rule ID.
        :type id: UUID

        :param type: Resource type of a custom pricing rule.
        :type type: LLMObsCustomPricingRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
