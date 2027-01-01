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
    from datadog_api_client.v1_20270101.model.threshold_palette_with_custom import ThresholdPaletteWithCustom
    from datadog_api_client.v1_20270101.model.text_format_replace import TextFormatReplace
    from datadog_api_client.v1_20270101.model.text_match_is import TextMatchIs
    from datadog_api_client.v1_20270101.model.text_match_is_not import TextMatchIsNot
    from datadog_api_client.v1_20270101.model.text_match_contains import TextMatchContains
    from datadog_api_client.v1_20270101.model.text_match_does_not_contain import TextMatchDoesNotContain
    from datadog_api_client.v1_20270101.model.text_match_starts_with import TextMatchStartsWith
    from datadog_api_client.v1_20270101.model.text_match_ends_with import TextMatchEndsWith
    from datadog_api_client.v1_20270101.model.text_format_replace_substring import TextFormatReplaceSubstring
    from datadog_api_client.v1_20270101.model.text_format_replace_all import TextFormatReplaceAll


class TextFormattingRule(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.text_match import TextMatch
        from datadog_api_client.v1_20270101.model.threshold_palette_with_custom import ThresholdPaletteWithCustom
        from datadog_api_client.v1_20270101.model.text_format_replace import TextFormatReplace

        return {
            "custom_bg_color": (str,),
            "custom_fg_color": (str,),
            "highlight_row": (bool,),
            "match": (TextMatch,),
            "palette": (ThresholdPaletteWithCustom,),
            "replace": (TextFormatReplace,),
        }

    attribute_map = {
        "custom_bg_color": "custom_bg_color",
        "custom_fg_color": "custom_fg_color",
        "highlight_row": "highlight_row",
        "match": "match",
        "palette": "palette",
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
        custom_bg_color: Union[str, UnsetType] = unset,
        custom_fg_color: Union[str, UnsetType] = unset,
        highlight_row: Union[bool, UnsetType] = unset,
        palette: Union[ThresholdPaletteWithCustom, str, UnsetType] = unset,
        replace: Union[TextFormatReplace, TextFormatReplaceSubstring, TextFormatReplaceAll, UnsetType] = unset,
        **kwargs,
    ):
        """
        Text replacement with optional cell and row colors.

        :param custom_bg_color: Custom bg color.
        :type custom_bg_color: str, optional

        :param custom_fg_color: Custom fg color.
        :type custom_fg_color: str, optional

        :param highlight_row: Highlight row.
        :type highlight_row: bool, optional

        :param match: Text Match.
        :type match: TextMatch

        :param palette: Threshold Palette With Custom.
        :type palette: ThresholdPaletteWithCustom, optional

        :param replace: Text replacement rule for widget labels.
        :type replace: TextFormatReplace, optional
        """
        if custom_bg_color is not unset:
            kwargs["custom_bg_color"] = custom_bg_color
        if custom_fg_color is not unset:
            kwargs["custom_fg_color"] = custom_fg_color
        if highlight_row is not unset:
            kwargs["highlight_row"] = highlight_row
        if palette is not unset:
            kwargs["palette"] = palette
        if replace is not unset:
            kwargs["replace"] = replace
        super().__init__(kwargs)

        self_.match = match
