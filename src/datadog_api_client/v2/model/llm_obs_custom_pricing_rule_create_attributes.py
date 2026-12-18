# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.llm_obs_custom_pricing_tier import LLMObsCustomPricingTier
    from datadog_api_client.v2.model.llm_obs_custom_pricing_model_match import LLMObsCustomPricingModelMatch
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_kind import LLMObsCustomPricingRuleKind
    from datadog_api_client.v2.model.llm_obs_custom_pricing_service_tier import LLMObsCustomPricingServiceTier


class LLMObsCustomPricingRuleCreateAttributes(ModelNormal):
    validations = {
        "cache_audio_read_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "cache_image_read_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "cache_read_input_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "cache_write_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "extra_tiers": {
            "max_items": 10,
        },
        "input_audio_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "input_image_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "multiplier": {
            "inclusive_maximum": 50,
            "exclusive_minimum": 0,
        },
        "non_cached_input_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "output_audio_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "output_image_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "output_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "storage_search_kcall": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "web_search_kcall": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_tier import LLMObsCustomPricingTier
        from datadog_api_client.v2.model.llm_obs_custom_pricing_model_match import LLMObsCustomPricingModelMatch
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_kind import LLMObsCustomPricingRuleKind
        from datadog_api_client.v2.model.llm_obs_custom_pricing_service_tier import LLMObsCustomPricingServiceTier

        return {
            "applies_to_tools": (bool,),
            "cache_audio_read_mtok": (float, none_type),
            "cache_image_read_mtok": (float, none_type),
            "cache_read_input_mtok": (float, none_type),
            "cache_write_mtok": (float, none_type),
            "extra_tiers": ([LLMObsCustomPricingTier],),
            "input_audio_mtok": (float, none_type),
            "input_image_mtok": (float, none_type),
            "model_id": (str, none_type),
            "model_match": (LLMObsCustomPricingModelMatch,),
            "multiplier": (float, none_type),
            "non_cached_input_mtok": (float, none_type),
            "output_audio_mtok": (float, none_type),
            "output_image_mtok": (float, none_type),
            "output_mtok": (float, none_type),
            "provider_id": (str,),
            "rule_type": (LLMObsCustomPricingRuleKind,),
            "service_tier": (LLMObsCustomPricingServiceTier,),
            "storage_search_kcall": (float, none_type),
            "web_search_kcall": (float, none_type),
        }

    attribute_map = {
        "applies_to_tools": "applies_to_tools",
        "cache_audio_read_mtok": "cache_audio_read_mtok",
        "cache_image_read_mtok": "cache_image_read_mtok",
        "cache_read_input_mtok": "cache_read_input_mtok",
        "cache_write_mtok": "cache_write_mtok",
        "extra_tiers": "extra_tiers",
        "input_audio_mtok": "input_audio_mtok",
        "input_image_mtok": "input_image_mtok",
        "model_id": "model_id",
        "model_match": "model_match",
        "multiplier": "multiplier",
        "non_cached_input_mtok": "non_cached_input_mtok",
        "output_audio_mtok": "output_audio_mtok",
        "output_image_mtok": "output_image_mtok",
        "output_mtok": "output_mtok",
        "provider_id": "provider_id",
        "rule_type": "rule_type",
        "service_tier": "service_tier",
        "storage_search_kcall": "storage_search_kcall",
        "web_search_kcall": "web_search_kcall",
    }

    def __init__(
        self_,
        provider_id: str,
        rule_type: LLMObsCustomPricingRuleKind,
        applies_to_tools: Union[bool, UnsetType] = unset,
        cache_audio_read_mtok: Union[float, none_type, UnsetType] = unset,
        cache_image_read_mtok: Union[float, none_type, UnsetType] = unset,
        cache_read_input_mtok: Union[float, none_type, UnsetType] = unset,
        cache_write_mtok: Union[float, none_type, UnsetType] = unset,
        extra_tiers: Union[List[LLMObsCustomPricingTier], UnsetType] = unset,
        input_audio_mtok: Union[float, none_type, UnsetType] = unset,
        input_image_mtok: Union[float, none_type, UnsetType] = unset,
        model_id: Union[str, none_type, UnsetType] = unset,
        model_match: Union[LLMObsCustomPricingModelMatch, none_type, UnsetType] = unset,
        multiplier: Union[float, none_type, UnsetType] = unset,
        non_cached_input_mtok: Union[float, none_type, UnsetType] = unset,
        output_audio_mtok: Union[float, none_type, UnsetType] = unset,
        output_image_mtok: Union[float, none_type, UnsetType] = unset,
        output_mtok: Union[float, none_type, UnsetType] = unset,
        service_tier: Union[LLMObsCustomPricingServiceTier, UnsetType] = unset,
        storage_search_kcall: Union[float, none_type, UnsetType] = unset,
        web_search_kcall: Union[float, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a new custom pricing rule. Rate fields are in USD per 1M tokens ( ``*_mtok`` )
        or USD per 1,000 calls ( ``*_kcall`` ), between 0 and 5000. A rate left out isn't set by the rule,
        so spans fall back to the next matching rule or the public rate.

        :param applies_to_tools: Whether the multiplier also applies to tool call rates. Only allowed on multiplier rules.
        :type applies_to_tools: bool, optional

        :param cache_audio_read_mtok: Cached audio input rate, in USD per 1M tokens.
        :type cache_audio_read_mtok: float, none_type, optional

        :param cache_image_read_mtok: Cached image input rate, in USD per 1M tokens.
        :type cache_image_read_mtok: float, none_type, optional

        :param cache_read_input_mtok: Cache-read input rate, in USD per 1M tokens.
        :type cache_read_input_mtok: float, none_type, optional

        :param cache_write_mtok: Cache-write input rate, in USD per 1M tokens.
        :type cache_write_mtok: float, none_type, optional

        :param extra_tiers: Long-context tiers, in strictly increasing ``min_input_tokens`` order. At most 10 tiers.
            Only allowed on ``custom_catalog_rates`` and ``custom_model`` rules.
        :type extra_tiers: [LLMObsCustomPricingTier], optional

        :param input_audio_mtok: Audio input rate, in USD per 1M tokens.
        :type input_audio_mtok: float, none_type, optional

        :param input_image_mtok: Image input rate, in USD per 1M tokens.
        :type input_image_mtok: float, none_type, optional

        :param model_id: The model ID, stored lowercase. Required on every rule type except ``multiplier_for_provider`` ,
            where it must not be set. Catalog rules must name a model in the public catalog.
            A ``custom_model`` rule must not use the ID of a catalog model.
        :type model_id: str, none_type, optional

        :param model_match: Additional model names that a ``custom_model`` rule applies to. Set exactly one key:
            ``equals`` , ``starts_with`` , ``ends_with`` , or ``contains`` with a non-empty string, or ``or``
            with a flat list of those conditions. Regular expressions, ``and`` , and nested ``or``
            are not supported. The compact JSON must be at most 1 KiB.
            Only allowed on ``custom_model`` rules.
        :type model_match: LLMObsCustomPricingModelMatch, none_type, optional

        :param multiplier: Factor applied to the public rates. Required on multiplier rules, where it must be
            greater than 0 and at most 50. Not allowed on other rule types.
        :type multiplier: float, none_type, optional

        :param non_cached_input_mtok: Non-cached input rate, in USD per 1M tokens. Required on ``custom_model`` rules.
        :type non_cached_input_mtok: float, none_type, optional

        :param output_audio_mtok: Audio output rate, in USD per 1M tokens.
        :type output_audio_mtok: float, none_type, optional

        :param output_image_mtok: Image output rate, in USD per 1M tokens.
        :type output_image_mtok: float, none_type, optional

        :param output_mtok: Output rate, in USD per 1M tokens. Required on ``custom_model`` rules.
        :type output_mtok: float, none_type, optional

        :param provider_id: The model provider ID, stored lowercase. Catalog rules must name a provider in the
            public catalog.
        :type provider_id: str

        :param rule_type: How the rule prices spans.
            ``multiplier_for_model`` scales the public rates of one catalog model.
            ``multiplier_for_provider`` scales the public rates of every catalog model from a provider.
            ``custom_catalog_rates`` overrides some or all public rates of a catalog model.
            ``custom_model`` prices a model that is not in the public catalog.
        :type rule_type: LLMObsCustomPricingRuleKind

        :param service_tier: The provider service tier the rule applies to. Only ``standard`` is supported.
        :type service_tier: LLMObsCustomPricingServiceTier, optional

        :param storage_search_kcall: Storage search rate, in USD per 1,000 calls.
        :type storage_search_kcall: float, none_type, optional

        :param web_search_kcall: Web search rate, in USD per 1,000 calls.
        :type web_search_kcall: float, none_type, optional
        """
        if applies_to_tools is not unset:
            kwargs["applies_to_tools"] = applies_to_tools
        if cache_audio_read_mtok is not unset:
            kwargs["cache_audio_read_mtok"] = cache_audio_read_mtok
        if cache_image_read_mtok is not unset:
            kwargs["cache_image_read_mtok"] = cache_image_read_mtok
        if cache_read_input_mtok is not unset:
            kwargs["cache_read_input_mtok"] = cache_read_input_mtok
        if cache_write_mtok is not unset:
            kwargs["cache_write_mtok"] = cache_write_mtok
        if extra_tiers is not unset:
            kwargs["extra_tiers"] = extra_tiers
        if input_audio_mtok is not unset:
            kwargs["input_audio_mtok"] = input_audio_mtok
        if input_image_mtok is not unset:
            kwargs["input_image_mtok"] = input_image_mtok
        if model_id is not unset:
            kwargs["model_id"] = model_id
        if model_match is not unset:
            kwargs["model_match"] = model_match
        if multiplier is not unset:
            kwargs["multiplier"] = multiplier
        if non_cached_input_mtok is not unset:
            kwargs["non_cached_input_mtok"] = non_cached_input_mtok
        if output_audio_mtok is not unset:
            kwargs["output_audio_mtok"] = output_audio_mtok
        if output_image_mtok is not unset:
            kwargs["output_image_mtok"] = output_image_mtok
        if output_mtok is not unset:
            kwargs["output_mtok"] = output_mtok
        if service_tier is not unset:
            kwargs["service_tier"] = service_tier
        if storage_search_kcall is not unset:
            kwargs["storage_search_kcall"] = storage_search_kcall
        if web_search_kcall is not unset:
            kwargs["web_search_kcall"] = web_search_kcall
        super().__init__(kwargs)

        self_.provider_id = provider_id
        self_.rule_type = rule_type
