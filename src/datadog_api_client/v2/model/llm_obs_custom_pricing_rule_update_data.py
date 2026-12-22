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
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_update_attributes import (
        LLMObsCustomPricingRuleUpdateAttributes,
    )
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType


class LLMObsCustomPricingRuleUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_update_attributes import (
            LLMObsCustomPricingRuleUpdateAttributes,
        )
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType

        return {
            "attributes": (LLMObsCustomPricingRuleUpdateAttributes,),
            "type": (LLMObsCustomPricingRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: LLMObsCustomPricingRuleUpdateAttributes, type: LLMObsCustomPricingRuleType, **kwargs
    ):
        """
        Data object of an update custom pricing rule request.

        :param attributes: Fields to change on a custom pricing rule, applied as a JSON merge patch: a field left out
            keeps its value, and ``null`` clears it. ``rule_type`` , ``provider_id`` , ``model_id`` , and
            ``service_tier`` can't change; if sent, they must match the stored rule. A provider-wide rule
            has no ``model_id`` , so only an omitted ``model_id`` or ``null`` matches it.
        :type attributes: LLMObsCustomPricingRuleUpdateAttributes

        :param type: Resource type of a custom pricing rule.
        :type type: LLMObsCustomPricingRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
