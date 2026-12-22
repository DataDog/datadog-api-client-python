# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.llm_obs_custom_pricing_tier import LLMObsCustomPricingTier
    from datadog_api_client.v2.model.llm_obs_custom_pricing_model_match import LLMObsCustomPricingModelMatch
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_kind import LLMObsCustomPricingRuleKind
    from datadog_api_client.v2.model.llm_obs_custom_pricing_service_tier import LLMObsCustomPricingServiceTier
    from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_status import LLMObsCustomPricingRuleStatus


class LLMObsCustomPricingRuleAttributes(ModelNormal):
    validations = {
        "extra_tiers": {
            "max_items": 10,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.llm_obs_custom_pricing_tier import LLMObsCustomPricingTier
        from datadog_api_client.v2.model.llm_obs_custom_pricing_model_match import LLMObsCustomPricingModelMatch
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_kind import LLMObsCustomPricingRuleKind
        from datadog_api_client.v2.model.llm_obs_custom_pricing_service_tier import LLMObsCustomPricingServiceTier
        from datadog_api_client.v2.model.llm_obs_custom_pricing_rule_status import LLMObsCustomPricingRuleStatus

        return {
            "applies_to_tools": (bool,),
            "cache_audio_read_mtok": (float, none_type),
            "cache_image_read_mtok": (float, none_type),
            "cache_read_input_mtok": (float, none_type),
            "cache_write_mtok": (float, none_type),
            "created_at": (datetime,),
            "created_by": (UUID,),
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
            "status": (LLMObsCustomPricingRuleStatus,),
            "storage_search_kcall": (float, none_type),
            "updated_at": (datetime,),
            "updated_by": (UUID,),
            "warnings": ([str],),
            "web_search_kcall": (float, none_type),
        }

    attribute_map = {
        "applies_to_tools": "applies_to_tools",
        "cache_audio_read_mtok": "cache_audio_read_mtok",
        "cache_image_read_mtok": "cache_image_read_mtok",
        "cache_read_input_mtok": "cache_read_input_mtok",
        "cache_write_mtok": "cache_write_mtok",
        "created_at": "created_at",
        "created_by": "created_by",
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
        "status": "status",
        "storage_search_kcall": "storage_search_kcall",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "warnings": "warnings",
        "web_search_kcall": "web_search_kcall",
    }

    def __init__(
        self_,
        applies_to_tools: bool,
        cache_audio_read_mtok: Union[float, none_type],
        cache_image_read_mtok: Union[float, none_type],
        cache_read_input_mtok: Union[float, none_type],
        cache_write_mtok: Union[float, none_type],
        created_at: datetime,
        created_by: UUID,
        extra_tiers: List[LLMObsCustomPricingTier],
        input_audio_mtok: Union[float, none_type],
        input_image_mtok: Union[float, none_type],
        model_id: Union[str, none_type],
        model_match: Union[LLMObsCustomPricingModelMatch, none_type],
        multiplier: Union[float, none_type],
        non_cached_input_mtok: Union[float, none_type],
        output_audio_mtok: Union[float, none_type],
        output_image_mtok: Union[float, none_type],
        output_mtok: Union[float, none_type],
        provider_id: str,
        rule_type: LLMObsCustomPricingRuleKind,
        service_tier: LLMObsCustomPricingServiceTier,
        status: LLMObsCustomPricingRuleStatus,
        storage_search_kcall: Union[float, none_type],
        updated_at: datetime,
        updated_by: UUID,
        web_search_kcall: Union[float, none_type],
        warnings: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a stored custom pricing rule. A rate that is ``null`` isn't set by the rule,
        so spans fall back to the next matching rule or the public rate.

        :param applies_to_tools: Whether the multiplier also applies to tool call rates.
        :type applies_to_tools: bool

        :param cache_audio_read_mtok: Cached audio input rate, in USD per 1M tokens.
        :type cache_audio_read_mtok: float, none_type

        :param cache_image_read_mtok: Cached image input rate, in USD per 1M tokens.
        :type cache_image_read_mtok: float, none_type

        :param cache_read_input_mtok: Cache-read input rate, in USD per 1M tokens.
        :type cache_read_input_mtok: float, none_type

        :param cache_write_mtok: Cache-write input rate, in USD per 1M tokens.
        :type cache_write_mtok: float, none_type

        :param created_at: When the rule was created.
        :type created_at: datetime

        :param created_by: UUID of the user who created the rule.
        :type created_by: UUID

        :param extra_tiers: Long-context tiers, in strictly increasing ``min_input_tokens`` order. At most 10 tiers.
            Only allowed on ``custom_catalog_rates`` and ``custom_model`` rules.
        :type extra_tiers: [LLMObsCustomPricingTier]

        :param input_audio_mtok: Audio input rate, in USD per 1M tokens.
        :type input_audio_mtok: float, none_type

        :param input_image_mtok: Image input rate, in USD per 1M tokens.
        :type input_image_mtok: float, none_type

        :param model_id: The lowercase model ID. ``null`` on ``multiplier_for_provider`` rules.
        :type model_id: str, none_type

        :param model_match: Additional model names that a ``custom_model`` rule applies to. Set exactly one key:
            ``equals`` , ``starts_with`` , ``ends_with`` , or ``contains`` with a non-empty string, or ``or``
            with a flat list of those conditions. Regular expressions, ``and`` , and nested ``or``
            are not supported. The compact JSON must be at most 1 KiB.
            Only allowed on ``custom_model`` rules.
        :type model_match: LLMObsCustomPricingModelMatch, none_type

        :param multiplier: Factor applied to the public rates. Set on multiplier rules only.
        :type multiplier: float, none_type

        :param non_cached_input_mtok: Non-cached input rate, in USD per 1M tokens.
        :type non_cached_input_mtok: float, none_type

        :param output_audio_mtok: Audio output rate, in USD per 1M tokens.
        :type output_audio_mtok: float, none_type

        :param output_image_mtok: Image output rate, in USD per 1M tokens.
        :type output_image_mtok: float, none_type

        :param output_mtok: Output rate, in USD per 1M tokens.
        :type output_mtok: float, none_type

        :param provider_id: The lowercase provider ID.
        :type provider_id: str

        :param rule_type: How the rule prices spans.
            ``multiplier_for_model`` scales the public rates of one catalog model.
            ``multiplier_for_provider`` scales the public rates of every catalog model from a provider.
            ``custom_catalog_rates`` overrides some or all public rates of a catalog model.
            ``custom_model`` prices a model that is not in the public catalog.
        :type rule_type: LLMObsCustomPricingRuleKind

        :param service_tier: The provider service tier the rule applies to. Only ``standard`` is supported.
        :type service_tier: LLMObsCustomPricingServiceTier

        :param status: Whether the rule still lines up with the public pricing catalog.
            ``active`` rules price matching spans. ``unmatched`` rules name a provider or model that is no
            longer in the catalog. The rule is kept, but no span resolves to it.
            ``custom_model`` rules don't depend on the catalog, so they are always ``active``.
        :type status: LLMObsCustomPricingRuleStatus

        :param storage_search_kcall: Storage search rate, in USD per 1,000 calls.
        :type storage_search_kcall: float, none_type

        :param updated_at: When the rule was last updated.
        :type updated_at: datetime

        :param updated_by: UUID of the user who last updated the rule.
        :type updated_by: UUID

        :param warnings: Warnings about the rule, returned on create and update only. For example, the API returns a warning
            for a ``custom_model`` rule whose ID the catalog prices as another model, or for a ``custom_catalog_rates``
            rule that sets base rates without ``extra_tiers`` on a model with public long-context tiers.
        :type warnings: [str], optional

        :param web_search_kcall: Web search rate, in USD per 1,000 calls.
        :type web_search_kcall: float, none_type
        """
        if warnings is not unset:
            kwargs["warnings"] = warnings
        super().__init__(kwargs)

        self_.applies_to_tools = applies_to_tools
        self_.cache_audio_read_mtok = cache_audio_read_mtok
        self_.cache_image_read_mtok = cache_image_read_mtok
        self_.cache_read_input_mtok = cache_read_input_mtok
        self_.cache_write_mtok = cache_write_mtok
        self_.created_at = created_at
        self_.created_by = created_by
        self_.extra_tiers = extra_tiers
        self_.input_audio_mtok = input_audio_mtok
        self_.input_image_mtok = input_image_mtok
        self_.model_id = model_id
        self_.model_match = model_match
        self_.multiplier = multiplier
        self_.non_cached_input_mtok = non_cached_input_mtok
        self_.output_audio_mtok = output_audio_mtok
        self_.output_image_mtok = output_image_mtok
        self_.output_mtok = output_mtok
        self_.provider_id = provider_id
        self_.rule_type = rule_type
        self_.service_tier = service_tier
        self_.status = status
        self_.storage_search_kcall = storage_search_kcall
        self_.updated_at = updated_at
        self_.updated_by = updated_by
        self_.web_search_kcall = web_search_kcall
