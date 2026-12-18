# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_rule import LLMObsCustomPricingCatalogRule
    from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_tier import LLMObsCustomPricingCatalogTier


class LLMObsCustomPricingCatalogModelAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_rule import LLMObsCustomPricingCatalogRule
        from datadog_api_client.v2.model.llm_obs_custom_pricing_catalog_tier import LLMObsCustomPricingCatalogTier

        return {
            "model_id": (str,),
            "model_rule": (LLMObsCustomPricingCatalogRule,),
            "provider_id": (str,),
            "provider_name": (str,),
            "provider_rule": (LLMObsCustomPricingCatalogRule,),
            "tiers": ([LLMObsCustomPricingCatalogTier],),
        }

    attribute_map = {
        "model_id": "model_id",
        "model_rule": "model_rule",
        "provider_id": "provider_id",
        "provider_name": "provider_name",
        "provider_rule": "provider_rule",
        "tiers": "tiers",
    }

    def __init__(
        self_,
        model_id: str,
        model_rule: Union[LLMObsCustomPricingCatalogRule, none_type],
        provider_id: str,
        provider_name: str,
        provider_rule: Union[LLMObsCustomPricingCatalogRule, none_type],
        tiers: List[LLMObsCustomPricingCatalogTier],
        **kwargs,
    ):
        """
        A public catalog model's rates, with the organization's rules that apply to it.

        :param model_id: The catalog model ID, in the catalog's casing.
        :type model_id: str

        :param model_rule: An organization rule that applies to a catalog model, or ``null`` if there is none.
        :type model_rule: LLMObsCustomPricingCatalogRule, none_type

        :param provider_id: The catalog provider ID.
        :type provider_id: str

        :param provider_name: The provider's display name.
        :type provider_name: str

        :param provider_rule: An organization rule that applies to a catalog model, or ``null`` if there is none.
        :type provider_rule: LLMObsCustomPricingCatalogRule, none_type

        :param tiers: The model's public pricing tiers, in increasing ``min_input_tokens`` order.
        :type tiers: [LLMObsCustomPricingCatalogTier]
        """
        super().__init__(kwargs)

        self_.model_id = model_id
        self_.model_rule = model_rule
        self_.provider_id = provider_id
        self_.provider_name = provider_name
        self_.provider_rule = provider_rule
        self_.tiers = tiers
