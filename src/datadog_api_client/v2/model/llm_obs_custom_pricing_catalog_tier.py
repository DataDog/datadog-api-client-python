# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


class LLMObsCustomPricingCatalogTier(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "cache_audio_read_mtok": (float, none_type),
            "cache_image_read_mtok": (float, none_type),
            "cache_read_input_mtok": (float, none_type),
            "cache_write_mtok": (float, none_type),
            "input_audio_mtok": (float, none_type),
            "input_image_mtok": (float, none_type),
            "max_input_tokens": (int, none_type),
            "min_input_tokens": (int,),
            "non_cached_input_mtok": (float,),
            "output_audio_mtok": (float, none_type),
            "output_image_mtok": (float, none_type),
            "output_mtok": (float,),
            "storage_search_kcall": (float, none_type),
            "web_search_kcall": (float, none_type),
        }

    attribute_map = {
        "cache_audio_read_mtok": "cache_audio_read_mtok",
        "cache_image_read_mtok": "cache_image_read_mtok",
        "cache_read_input_mtok": "cache_read_input_mtok",
        "cache_write_mtok": "cache_write_mtok",
        "input_audio_mtok": "input_audio_mtok",
        "input_image_mtok": "input_image_mtok",
        "max_input_tokens": "max_input_tokens",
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
        cache_audio_read_mtok: Union[float, none_type],
        cache_image_read_mtok: Union[float, none_type],
        cache_read_input_mtok: Union[float, none_type],
        cache_write_mtok: Union[float, none_type],
        input_audio_mtok: Union[float, none_type],
        input_image_mtok: Union[float, none_type],
        max_input_tokens: Union[int, none_type],
        min_input_tokens: int,
        non_cached_input_mtok: float,
        output_audio_mtok: Union[float, none_type],
        output_image_mtok: Union[float, none_type],
        output_mtok: float,
        storage_search_kcall: Union[float, none_type],
        web_search_kcall: Union[float, none_type],
        **kwargs,
    ):
        """
        Public rates of a catalog model for an input token range. A rate that is ``null`` isn't
        defined in the catalog.

        :param cache_audio_read_mtok: Cached audio input rate, in USD per 1M tokens.
        :type cache_audio_read_mtok: float, none_type

        :param cache_image_read_mtok: Cached image input rate, in USD per 1M tokens.
        :type cache_image_read_mtok: float, none_type

        :param cache_read_input_mtok: Cache-read input rate, in USD per 1M tokens.
        :type cache_read_input_mtok: float, none_type

        :param cache_write_mtok: Cache-write input rate, in USD per 1M tokens.
        :type cache_write_mtok: float, none_type

        :param input_audio_mtok: Audio input rate, in USD per 1M tokens.
        :type input_audio_mtok: float, none_type

        :param input_image_mtok: Image input rate, in USD per 1M tokens.
        :type input_image_mtok: float, none_type

        :param max_input_tokens: The input token count up to which the tier applies. ``null`` for the last tier.
        :type max_input_tokens: int, none_type

        :param min_input_tokens: The input token count from which the tier applies.
        :type min_input_tokens: int

        :param non_cached_input_mtok: Non-cached input rate, in USD per 1M tokens.
        :type non_cached_input_mtok: float

        :param output_audio_mtok: Audio output rate, in USD per 1M tokens.
        :type output_audio_mtok: float, none_type

        :param output_image_mtok: Image output rate, in USD per 1M tokens.
        :type output_image_mtok: float, none_type

        :param output_mtok: Output rate, in USD per 1M tokens.
        :type output_mtok: float

        :param storage_search_kcall: Storage search rate, in USD per 1,000 calls.
        :type storage_search_kcall: float, none_type

        :param web_search_kcall: Web search rate, in USD per 1,000 calls.
        :type web_search_kcall: float, none_type
        """
        super().__init__(kwargs)

        self_.cache_audio_read_mtok = cache_audio_read_mtok
        self_.cache_image_read_mtok = cache_image_read_mtok
        self_.cache_read_input_mtok = cache_read_input_mtok
        self_.cache_write_mtok = cache_write_mtok
        self_.input_audio_mtok = input_audio_mtok
        self_.input_image_mtok = input_image_mtok
        self_.max_input_tokens = max_input_tokens
        self_.min_input_tokens = min_input_tokens
        self_.non_cached_input_mtok = non_cached_input_mtok
        self_.output_audio_mtok = output_audio_mtok
        self_.output_image_mtok = output_image_mtok
        self_.output_mtok = output_mtok
        self_.storage_search_kcall = storage_search_kcall
        self_.web_search_kcall = web_search_kcall
