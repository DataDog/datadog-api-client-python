"""
Update a custom pricing rule returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.agent_observability_api import AgentObservabilityApi
from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_kind import LLMObsCustomPricingRuleKind
from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_type import LLMObsCustomPricingRuleType
from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_update_attributes import (
    LLMObsCustomPricingRuleUpdateAttributes,
)
from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_update_data import LLMObsCustomPricingRuleUpdateData
from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_update_request import LLMObsCustomPricingRuleUpdateRequest
from datadog_api_client.v2.model.llm_obs_custom_pricing_service_tier import LLMObsCustomPricingServiceTier
from datadog_api_client.v2.model.llm_obs_custom_pricing_tier import LLMObsCustomPricingTier
from uuid import UUID

body = LLMObsCustomPricingRuleUpdateRequest(
    data=LLMObsCustomPricingRuleUpdateData(
        attributes=LLMObsCustomPricingRuleUpdateAttributes(
            applies_to_tools=None,
            cache_audio_read_mtok=None,
            cache_image_read_mtok=None,
            cache_read_input_mtok=None,
            cache_write_mtok=None,
            extra_tiers=[
                LLMObsCustomPricingTier(
                    cache_audio_read_mtok=0.5,
                    cache_image_read_mtok=0.5,
                    cache_read_input_mtok=0.5,
                    cache_write_mtok=3.75,
                    input_audio_mtok=40.0,
                    input_image_mtok=5.0,
                    min_input_tokens=200000,
                    non_cached_input_mtok=5.0,
                    output_audio_mtok=80.0,
                    output_image_mtok=40.0,
                    output_mtok=22.5,
                    storage_search_kcall=2.5,
                    web_search_kcall=10.0,
                ),
            ],
            input_audio_mtok=None,
            input_image_mtok=None,
            model_id="gpt-4o",
            model_match=None,
            multiplier=None,
            non_cached_input_mtok=None,
            output_audio_mtok=None,
            output_image_mtok=None,
            output_mtok=3.0,
            provider_id="openai",
            rule_type=LLMObsCustomPricingRuleKind.CUSTOM_CATALOG_RATES,
            service_tier=LLMObsCustomPricingServiceTier.STANDARD,
            storage_search_kcall=None,
            web_search_kcall=None,
        ),
        type=LLMObsCustomPricingRuleType.CUSTOM_PRICING_RULES,
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
configuration.unstable_operations["update_llm_obs_custom_pricing_rule"] = True
with ApiClient(configuration) as api_client:
    api_instance = AgentObservabilityApi(api_client)
    response = api_instance.update_llm_obs_custom_pricing_rule(
        rule_id=UUID("9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d"), body=body
    )

    print(response)
