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
    from datadog_api_client.v1_20270101.model.range_palette import RangePalette
    from datadog_api_client.v1_20270101.model.scale_type import ScaleType
    from datadog_api_client.v1_20270101.model.range_formatting_rule_type import RangeFormattingRuleType


class RangeFormattingRule(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.range_palette import RangePalette
        from datadog_api_client.v1_20270101.model.scale_type import ScaleType
        from datadog_api_client.v1_20270101.model.range_formatting_rule_type import RangeFormattingRuleType

        return {
            "max": (float,),
            "min": (float,),
            "palette": (RangePalette,),
            "reverse": (bool,),
            "scale": (ScaleType,),
            "type": (RangeFormattingRuleType,),
        }

    attribute_map = {
        "max": "max",
        "min": "min",
        "palette": "palette",
        "reverse": "reverse",
        "scale": "scale",
        "type": "type",
    }

    def __init__(
        self_,
        palette: RangePalette,
        type: RangeFormattingRuleType,
        max: Union[float, UnsetType] = unset,
        min: Union[float, UnsetType] = unset,
        reverse: Union[bool, UnsetType] = unset,
        scale: Union[ScaleType, UnsetType] = unset,
        **kwargs,
    ):
        """
        A rule that formats values according to where they fall on a range or scale

        For example, can be used to implement a color scale whose shade is based on the data value's position along the scale

        :param max: Max.
        :type max: float, optional

        :param min: Min.
        :type min: float, optional

        :param palette: Range Palette.
        :type palette: RangePalette

        :param reverse: Whether to reverse the color palette scale, making high values get mapped to the low end of the scale
        :type reverse: bool, optional

        :param scale: Scale Type.
        :type scale: ScaleType, optional

        :param type: Type discriminator.
        :type type: RangeFormattingRuleType
        """
        if max is not unset:
            kwargs["max"] = max
        if min is not unset:
            kwargs["min"] = min
        if reverse is not unset:
            kwargs["reverse"] = reverse
        if scale is not unset:
            kwargs["scale"] = scale
        super().__init__(kwargs)

        self_.palette = palette
        self_.type = type
