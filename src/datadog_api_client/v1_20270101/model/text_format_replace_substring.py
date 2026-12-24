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
    from datadog_api_client.v1_20270101.model.text_format_replace_substring_type import TextFormatReplaceSubstringType


class TextFormatReplaceSubstring(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.text_format_replace_substring_type import (
            TextFormatReplaceSubstringType,
        )

        return {
            "substring": (str,),
            "type": (TextFormatReplaceSubstringType,),
            "_with": (str,),
        }

    attribute_map = {
        "substring": "substring",
        "type": "type",
        "_with": "with",
    }

    def __init__(self_, substring: str, type: TextFormatReplaceSubstringType, _with: str, **kwargs):
        """
        Text Format Replace Substring.

        :param substring: Substring.
        :type substring: str

        :param type: Type discriminator.
        :type type: TextFormatReplaceSubstringType

        :param _with: With.
        :type _with: str
        """
        super().__init__(kwargs)

        self_.substring = substring
        self_.type = type
        self_._with = _with
