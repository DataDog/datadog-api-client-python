# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.text_match import TextMatch
    from datadog_api_client.v1_20270101.model.text_format_replace import TextFormatReplace
    from datadog_api_client.v1_20270101.model.text_match_is import TextMatchIs
    from datadog_api_client.v1_20270101.model.text_match_is_not import TextMatchIsNot
    from datadog_api_client.v1_20270101.model.text_match_contains import TextMatchContains
    from datadog_api_client.v1_20270101.model.text_match_does_not_contain import TextMatchDoesNotContain
    from datadog_api_client.v1_20270101.model.text_match_starts_with import TextMatchStartsWith
    from datadog_api_client.v1_20270101.model.text_match_ends_with import TextMatchEndsWith
    from datadog_api_client.v1_20270101.model.text_format_replace_substring import TextFormatReplaceSubstring
    from datadog_api_client.v1_20270101.model.text_format_replace_all import TextFormatReplaceAll


class TextReplacementRule(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.text_match import TextMatch
        from datadog_api_client.v1_20270101.model.text_format_replace import TextFormatReplace

        return {
            "match": (TextMatch,),
            "replace": (TextFormatReplace,),
        }

    attribute_map = {
        "match": "match",
        "replace": "replace",
    }

    def __init__(
        self_,
        match: Union[
            TextMatch,
            TextMatchIs,
            TextMatchIsNot,
            TextMatchContains,
            TextMatchDoesNotContain,
            TextMatchStartsWith,
            TextMatchEndsWith,
        ],
        replace: Union[TextFormatReplace, TextFormatReplaceSubstring, TextFormatReplaceAll, UnsetType] = unset,
        **kwargs,
    ):
        """
        Text Replacement Rule.

        :param match: Text Match.
        :type match: TextMatch

        :param replace: Text replacement rule for widget labels.
        :type replace: TextFormatReplace, optional
        """
        if replace is not unset:
            kwargs["replace"] = replace
        super().__init__(kwargs)

        self_.match = match
