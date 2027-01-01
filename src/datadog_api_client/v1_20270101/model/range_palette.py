# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RangePalette(ModelSimple):
    """
    Range Palette.

    :param value: Must be one of ["transparent_to_green", "transparent_to_orange", "transparent_to_red", "transparent_to_blue", "red_transparent_green", "red_transparent_blue", "vivid_transparent_to_green", "vivid_transparent_to_orange", "vivid_transparent_to_red", "vivid_transparent_to_blue", "vivid_red_transparent_green", "vivid_red_transparent_blue"].
    :type value: str
    """

    allowed_values = {
        "transparent_to_green",
        "transparent_to_orange",
        "transparent_to_red",
        "transparent_to_blue",
        "red_transparent_green",
        "red_transparent_blue",
        "vivid_transparent_to_green",
        "vivid_transparent_to_orange",
        "vivid_transparent_to_red",
        "vivid_transparent_to_blue",
        "vivid_red_transparent_green",
        "vivid_red_transparent_blue",
    }
    TRANSPARENT_TO_GREEN: ClassVar["RangePalette"]
    TRANSPARENT_TO_ORANGE: ClassVar["RangePalette"]
    TRANSPARENT_TO_RED: ClassVar["RangePalette"]
    TRANSPARENT_TO_BLUE: ClassVar["RangePalette"]
    RED_TRANSPARENT_GREEN: ClassVar["RangePalette"]
    RED_TRANSPARENT_BLUE: ClassVar["RangePalette"]
    VIVID_TRANSPARENT_TO_GREEN: ClassVar["RangePalette"]
    VIVID_TRANSPARENT_TO_ORANGE: ClassVar["RangePalette"]
    VIVID_TRANSPARENT_TO_RED: ClassVar["RangePalette"]
    VIVID_TRANSPARENT_TO_BLUE: ClassVar["RangePalette"]
    VIVID_RED_TRANSPARENT_GREEN: ClassVar["RangePalette"]
    VIVID_RED_TRANSPARENT_BLUE: ClassVar["RangePalette"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RangePalette.TRANSPARENT_TO_GREEN = RangePalette("transparent_to_green")
RangePalette.TRANSPARENT_TO_ORANGE = RangePalette("transparent_to_orange")
RangePalette.TRANSPARENT_TO_RED = RangePalette("transparent_to_red")
RangePalette.TRANSPARENT_TO_BLUE = RangePalette("transparent_to_blue")
RangePalette.RED_TRANSPARENT_GREEN = RangePalette("red_transparent_green")
RangePalette.RED_TRANSPARENT_BLUE = RangePalette("red_transparent_blue")
RangePalette.VIVID_TRANSPARENT_TO_GREEN = RangePalette("vivid_transparent_to_green")
RangePalette.VIVID_TRANSPARENT_TO_ORANGE = RangePalette("vivid_transparent_to_orange")
RangePalette.VIVID_TRANSPARENT_TO_RED = RangePalette("vivid_transparent_to_red")
RangePalette.VIVID_TRANSPARENT_TO_BLUE = RangePalette("vivid_transparent_to_blue")
RangePalette.VIVID_RED_TRANSPARENT_GREEN = RangePalette("vivid_red_transparent_green")
RangePalette.VIVID_RED_TRANSPARENT_BLUE = RangePalette("vivid_red_transparent_blue")
