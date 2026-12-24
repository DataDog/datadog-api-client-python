# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TreeWidgetPalette(ModelSimple):
    """
    Color palette for treemap and sunburst widgets.

    :param value: Must be one of ["success", "red", "green", "orange", "gray", "dog_classic", "dog_classic_area", "dog_classic_line", "dog_classic_bars", "dog_highlight", "monitor_state", "yellow_to_green", "green_to_orange", "hostmap_blues", "hostmap_green_red", "hostmap_green_orange_red", "hostmap_blue_red", "dark_grey", "pride", "GnBu", "YlOrRd", "Purples", "Blues", "Oranges", "Reds", "Greens", "Greys", "status_errors", "status_warnings", "status_successes", "Plasma", "Viridis", "dogcat", "datadog16", "pa_classic_line", "pa_classic_area", "pa_classic_bars", "pa_datadog16", "classic", "Cool_hm", "Warm_hm", "Yellow / Green", "Green / Orange", "Green / Red", "Green / Orange / Red", "Blue / Red", "Good - bad", "cool", "ocean", "warm", "fire", "warn", "purple", "grey", "blue", "dd20", "semantic"].
    :type value: str
    """

    allowed_values = {
        "success",
        "red",
        "green",
        "orange",
        "gray",
        "dog_classic",
        "dog_classic_area",
        "dog_classic_line",
        "dog_classic_bars",
        "dog_highlight",
        "monitor_state",
        "yellow_to_green",
        "green_to_orange",
        "hostmap_blues",
        "hostmap_green_red",
        "hostmap_green_orange_red",
        "hostmap_blue_red",
        "dark_grey",
        "pride",
        "GnBu",
        "YlOrRd",
        "Purples",
        "Blues",
        "Oranges",
        "Reds",
        "Greens",
        "Greys",
        "status_errors",
        "status_warnings",
        "status_successes",
        "Plasma",
        "Viridis",
        "dogcat",
        "datadog16",
        "pa_classic_line",
        "pa_classic_area",
        "pa_classic_bars",
        "pa_datadog16",
        "classic",
        "Cool_hm",
        "Warm_hm",
        "Yellow / Green",
        "Green / Orange",
        "Green / Red",
        "Green / Orange / Red",
        "Blue / Red",
        "Good - bad",
        "cool",
        "ocean",
        "warm",
        "fire",
        "warn",
        "purple",
        "grey",
        "blue",
        "dd20",
        "semantic",
    }
    SUCCESS: ClassVar["TreeWidgetPalette"]
    RED: ClassVar["TreeWidgetPalette"]
    GREEN: ClassVar["TreeWidgetPalette"]
    ORANGE: ClassVar["TreeWidgetPalette"]
    GRAY: ClassVar["TreeWidgetPalette"]
    DOG_CLASSIC: ClassVar["TreeWidgetPalette"]
    DOG_CLASSIC_AREA: ClassVar["TreeWidgetPalette"]
    DOG_CLASSIC_LINE: ClassVar["TreeWidgetPalette"]
    DOG_CLASSIC_BARS: ClassVar["TreeWidgetPalette"]
    DOG_HIGHLIGHT: ClassVar["TreeWidgetPalette"]
    MONITOR_STATE: ClassVar["TreeWidgetPalette"]
    YELLOW_TO_GREEN: ClassVar["TreeWidgetPalette"]
    GREEN_TO_ORANGE: ClassVar["TreeWidgetPalette"]
    HOSTMAP_BLUES: ClassVar["TreeWidgetPalette"]
    HOSTMAP_GREEN_RED: ClassVar["TreeWidgetPalette"]
    HOSTMAP_GREEN_ORANGE_RED: ClassVar["TreeWidgetPalette"]
    HOSTMAP_BLUE_RED: ClassVar["TreeWidgetPalette"]
    DARK_GREY: ClassVar["TreeWidgetPalette"]
    PRIDE: ClassVar["TreeWidgetPalette"]
    GNBU: ClassVar["TreeWidgetPalette"]
    YLORRD: ClassVar["TreeWidgetPalette"]
    PURPLES: ClassVar["TreeWidgetPalette"]
    BLUES: ClassVar["TreeWidgetPalette"]
    ORANGES: ClassVar["TreeWidgetPalette"]
    REDS: ClassVar["TreeWidgetPalette"]
    GREENS: ClassVar["TreeWidgetPalette"]
    GREYS: ClassVar["TreeWidgetPalette"]
    STATUS_ERRORS: ClassVar["TreeWidgetPalette"]
    STATUS_WARNINGS: ClassVar["TreeWidgetPalette"]
    STATUS_SUCCESSES: ClassVar["TreeWidgetPalette"]
    PLASMA: ClassVar["TreeWidgetPalette"]
    VIRIDIS: ClassVar["TreeWidgetPalette"]
    DOGCAT: ClassVar["TreeWidgetPalette"]
    DATADOG16: ClassVar["TreeWidgetPalette"]
    PA_CLASSIC_LINE: ClassVar["TreeWidgetPalette"]
    PA_CLASSIC_AREA: ClassVar["TreeWidgetPalette"]
    PA_CLASSIC_BARS: ClassVar["TreeWidgetPalette"]
    PA_DATADOG16: ClassVar["TreeWidgetPalette"]
    CLASSIC: ClassVar["TreeWidgetPalette"]
    COOL_HM: ClassVar["TreeWidgetPalette"]
    WARM_HM: ClassVar["TreeWidgetPalette"]
    YELLOW___GREEN: ClassVar["TreeWidgetPalette"]
    GREEN___ORANGE: ClassVar["TreeWidgetPalette"]
    GREEN___RED: ClassVar["TreeWidgetPalette"]
    GREEN___ORANGE___RED: ClassVar["TreeWidgetPalette"]
    BLUE___RED: ClassVar["TreeWidgetPalette"]
    GOOD___BAD: ClassVar["TreeWidgetPalette"]
    COOL: ClassVar["TreeWidgetPalette"]
    OCEAN: ClassVar["TreeWidgetPalette"]
    WARM: ClassVar["TreeWidgetPalette"]
    FIRE: ClassVar["TreeWidgetPalette"]
    WARN: ClassVar["TreeWidgetPalette"]
    PURPLE: ClassVar["TreeWidgetPalette"]
    GREY: ClassVar["TreeWidgetPalette"]
    BLUE: ClassVar["TreeWidgetPalette"]
    DD20: ClassVar["TreeWidgetPalette"]
    SEMANTIC: ClassVar["TreeWidgetPalette"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TreeWidgetPalette.SUCCESS = TreeWidgetPalette("success")
TreeWidgetPalette.RED = TreeWidgetPalette("red")
TreeWidgetPalette.GREEN = TreeWidgetPalette("green")
TreeWidgetPalette.ORANGE = TreeWidgetPalette("orange")
TreeWidgetPalette.GRAY = TreeWidgetPalette("gray")
TreeWidgetPalette.DOG_CLASSIC = TreeWidgetPalette("dog_classic")
TreeWidgetPalette.DOG_CLASSIC_AREA = TreeWidgetPalette("dog_classic_area")
TreeWidgetPalette.DOG_CLASSIC_LINE = TreeWidgetPalette("dog_classic_line")
TreeWidgetPalette.DOG_CLASSIC_BARS = TreeWidgetPalette("dog_classic_bars")
TreeWidgetPalette.DOG_HIGHLIGHT = TreeWidgetPalette("dog_highlight")
TreeWidgetPalette.MONITOR_STATE = TreeWidgetPalette("monitor_state")
TreeWidgetPalette.YELLOW_TO_GREEN = TreeWidgetPalette("yellow_to_green")
TreeWidgetPalette.GREEN_TO_ORANGE = TreeWidgetPalette("green_to_orange")
TreeWidgetPalette.HOSTMAP_BLUES = TreeWidgetPalette("hostmap_blues")
TreeWidgetPalette.HOSTMAP_GREEN_RED = TreeWidgetPalette("hostmap_green_red")
TreeWidgetPalette.HOSTMAP_GREEN_ORANGE_RED = TreeWidgetPalette("hostmap_green_orange_red")
TreeWidgetPalette.HOSTMAP_BLUE_RED = TreeWidgetPalette("hostmap_blue_red")
TreeWidgetPalette.DARK_GREY = TreeWidgetPalette("dark_grey")
TreeWidgetPalette.PRIDE = TreeWidgetPalette("pride")
TreeWidgetPalette.GNBU = TreeWidgetPalette("GnBu")
TreeWidgetPalette.YLORRD = TreeWidgetPalette("YlOrRd")
TreeWidgetPalette.PURPLES = TreeWidgetPalette("Purples")
TreeWidgetPalette.BLUES = TreeWidgetPalette("Blues")
TreeWidgetPalette.ORANGES = TreeWidgetPalette("Oranges")
TreeWidgetPalette.REDS = TreeWidgetPalette("Reds")
TreeWidgetPalette.GREENS = TreeWidgetPalette("Greens")
TreeWidgetPalette.GREYS = TreeWidgetPalette("Greys")
TreeWidgetPalette.STATUS_ERRORS = TreeWidgetPalette("status_errors")
TreeWidgetPalette.STATUS_WARNINGS = TreeWidgetPalette("status_warnings")
TreeWidgetPalette.STATUS_SUCCESSES = TreeWidgetPalette("status_successes")
TreeWidgetPalette.PLASMA = TreeWidgetPalette("Plasma")
TreeWidgetPalette.VIRIDIS = TreeWidgetPalette("Viridis")
TreeWidgetPalette.DOGCAT = TreeWidgetPalette("dogcat")
TreeWidgetPalette.DATADOG16 = TreeWidgetPalette("datadog16")
TreeWidgetPalette.PA_CLASSIC_LINE = TreeWidgetPalette("pa_classic_line")
TreeWidgetPalette.PA_CLASSIC_AREA = TreeWidgetPalette("pa_classic_area")
TreeWidgetPalette.PA_CLASSIC_BARS = TreeWidgetPalette("pa_classic_bars")
TreeWidgetPalette.PA_DATADOG16 = TreeWidgetPalette("pa_datadog16")
TreeWidgetPalette.CLASSIC = TreeWidgetPalette("classic")
TreeWidgetPalette.COOL_HM = TreeWidgetPalette("Cool_hm")
TreeWidgetPalette.WARM_HM = TreeWidgetPalette("Warm_hm")
TreeWidgetPalette.YELLOW___GREEN = TreeWidgetPalette("Yellow / Green")
TreeWidgetPalette.GREEN___ORANGE = TreeWidgetPalette("Green / Orange")
TreeWidgetPalette.GREEN___RED = TreeWidgetPalette("Green / Red")
TreeWidgetPalette.GREEN___ORANGE___RED = TreeWidgetPalette("Green / Orange / Red")
TreeWidgetPalette.BLUE___RED = TreeWidgetPalette("Blue / Red")
TreeWidgetPalette.GOOD___BAD = TreeWidgetPalette("Good - bad")
TreeWidgetPalette.COOL = TreeWidgetPalette("cool")
TreeWidgetPalette.OCEAN = TreeWidgetPalette("ocean")
TreeWidgetPalette.WARM = TreeWidgetPalette("warm")
TreeWidgetPalette.FIRE = TreeWidgetPalette("fire")
TreeWidgetPalette.WARN = TreeWidgetPalette("warn")
TreeWidgetPalette.PURPLE = TreeWidgetPalette("purple")
TreeWidgetPalette.GREY = TreeWidgetPalette("grey")
TreeWidgetPalette.BLUE = TreeWidgetPalette("blue")
TreeWidgetPalette.DD20 = TreeWidgetPalette("dd20")
TreeWidgetPalette.SEMANTIC = TreeWidgetPalette("semantic")
