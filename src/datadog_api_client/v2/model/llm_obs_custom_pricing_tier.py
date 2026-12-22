# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class LLMObsCustomPricingTier(ModelNormal):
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
        "input_audio_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
        },
        "input_image_mtok": {
            "inclusive_maximum": 5000,
            "inclusive_minimum": 0,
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
        return {
            "cache_audio_read_mtok": (float,),
            "cache_image_read_mtok": (float,),
            "cache_read_input_mtok": (float,),
            "cache_write_mtok": (float,),
            "input_audio_mtok": (float,),
            "input_image_mtok": (float,),
            "min_input_tokens": (int,),
            "non_cached_input_mtok": (float,),
            "output_audio_mtok": (float,),
            "output_image_mtok": (float,),
            "output_mtok": (float,),
            "storage_search_kcall": (float,),
            "web_search_kcall": (float,),
        }

    attribute_map = {
        "cache_audio_read_mtok": "cache_audio_read_mtok",
        "cache_image_read_mtok": "cache_image_read_mtok",
        "cache_read_input_mtok": "cache_read_input_mtok",
        "cache_write_mtok": "cache_write_mtok",
        "input_audio_mtok": "input_audio_mtok",
        "input_image_mtok": "input_image_mtok",
        "min_input_tokens": "min_input_tokens",
        "non_cached_input_mtok": "non_cached_input_mtok",
        "output_audio_mtok": "output_audio_mtok",
        "output_image_mtok": "output_image_mtok",
        "output_mtok": "output_mtok",
        "storage_search_kcall": "storage_search_kcall",
        "web_search_kcall": "web_search_kcall",
    }

    def __init__(
        self_,
        min_input_tokens: int,
        cache_audio_read_mtok: Union[float, UnsetType] = unset,
        cache_image_read_mtok: Union[float, UnsetType] = unset,
        cache_read_input_mtok: Union[float, UnsetType] = unset,
        cache_write_mtok: Union[float, UnsetType] = unset,
        input_audio_mtok: Union[float, UnsetType] = unset,
        input_image_mtok: Union[float, UnsetType] = unset,
        non_cached_input_mtok: Union[float, UnsetType] = unset,
        output_audio_mtok: Union[float, UnsetType] = unset,
        output_image_mtok: Union[float, UnsetType] = unset,
        output_mtok: Union[float, UnsetType] = unset,
        storage_search_kcall: Union[float, UnsetType] = unset,
        web_search_kcall: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Rates that apply from ``min_input_tokens`` input tokens up to the next tier.
        A rate left out is not set by the tier. Set at least one rate.

        :param cache_audio_read_mtok: Cached audio input rate, in USD per 1M tokens.
        :type cache_audio_read_mtok: float, optional

        :param cache_image_read_mtok: Cached image input rate, in USD per 1M tokens.
        :type cache_image_read_mtok: float, optional

        :param cache_read_input_mtok: Cache-read input rate, in USD per 1M tokens.
        :type cache_read_input_mtok: float, optional

        :param cache_write_mtok: Cache-write input rate, in USD per 1M tokens.
        :type cache_write_mtok: float, optional

        :param input_audio_mtok: Audio input rate, in USD per 1M tokens.
        :type input_audio_mtok: float, optional

        :param input_image_mtok: Image input rate, in USD per 1M tokens.
        :type input_image_mtok: float, optional

        :param min_input_tokens: The input token count from which the tier applies. Must be greater than 0
            and greater than the previous tier's ``min_input_tokens``.
        :type min_input_tokens: int

        :param non_cached_input_mtok: Non-cached input rate, in USD per 1M tokens.
        :type non_cached_input_mtok: float, optional

        :param output_audio_mtok: Audio output rate, in USD per 1M tokens.
        :type output_audio_mtok: float, optional

        :param output_image_mtok: Image output rate, in USD per 1M tokens.
        :type output_image_mtok: float, optional

        :param output_mtok: Output rate, in USD per 1M tokens.
        :type output_mtok: float, optional

        :param storage_search_kcall: Storage search rate, in USD per 1,000 calls.
        :type storage_search_kcall: float, optional

        :param web_search_kcall: Web search rate, in USD per 1,000 calls.
        :type web_search_kcall: float, optional
        """
        if cache_audio_read_mtok is not unset:
            kwargs["cache_audio_read_mtok"] = cache_audio_read_mtok
        if cache_image_read_mtok is not unset:
            kwargs["cache_image_read_mtok"] = cache_image_read_mtok
        if cache_read_input_mtok is not unset:
            kwargs["cache_read_input_mtok"] = cache_read_input_mtok
        if cache_write_mtok is not unset:
            kwargs["cache_write_mtok"] = cache_write_mtok
        if input_audio_mtok is not unset:
            kwargs["input_audio_mtok"] = input_audio_mtok
        if input_image_mtok is not unset:
            kwargs["input_image_mtok"] = input_image_mtok
        if non_cached_input_mtok is not unset:
            kwargs["non_cached_input_mtok"] = non_cached_input_mtok
        if output_audio_mtok is not unset:
            kwargs["output_audio_mtok"] = output_audio_mtok
        if output_image_mtok is not unset:
            kwargs["output_image_mtok"] = output_image_mtok
        if output_mtok is not unset:
            kwargs["output_mtok"] = output_mtok
        if storage_search_kcall is not unset:
            kwargs["storage_search_kcall"] = storage_search_kcall
        if web_search_kcall is not unset:
            kwargs["web_search_kcall"] = web_search_kcall
        super().__init__(kwargs)

        self_.min_input_tokens = min_input_tokens
