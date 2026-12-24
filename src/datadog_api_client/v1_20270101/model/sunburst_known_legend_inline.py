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
    from datadog_api_client.v1_20270101.model.sunburst_known_legend_inline_type import SunburstKnownLegendInlineType


class SunburstKnownLegendInline(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.sunburst_known_legend_inline_type import SunburstKnownLegendInlineType

        return {
            "hide_percent": (bool,),
            "hide_value": (bool,),
            "type": (SunburstKnownLegendInlineType,),
        }

    attribute_map = {
        "hide_percent": "hide_percent",
        "hide_value": "hide_value",
        "type": "type",
    }

    def __init__(
        self_,
        type: SunburstKnownLegendInlineType,
        hide_percent: Union[bool, UnsetType] = unset,
        hide_value: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Sunburst Known Legend Inline.

        :param hide_percent: Hide percent.
        :type hide_percent: bool, optional

        :param hide_value: Hide value.
        :type hide_value: bool, optional

        :param type: Type discriminator.
        :type type: SunburstKnownLegendInlineType
        """
        if hide_percent is not unset:
            kwargs["hide_percent"] = hide_percent
        if hide_value is not unset:
            kwargs["hide_value"] = hide_value
        super().__init__(kwargs)

        self_.type = type
