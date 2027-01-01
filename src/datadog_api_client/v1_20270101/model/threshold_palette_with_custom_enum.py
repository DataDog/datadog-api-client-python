# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ThresholdPaletteWithCustomEnum(ModelSimple):
    """
    Threshold Palette With Custom Enum.

    :param value: Must be one of ["custom_bg", "custom_text", "custom_image"].
    :type value: str
    """

    allowed_values = {
        "custom_bg",
        "custom_text",
        "custom_image",
    }
    CUSTOM_BG: ClassVar["ThresholdPaletteWithCustomEnum"]
    CUSTOM_TEXT: ClassVar["ThresholdPaletteWithCustomEnum"]
    CUSTOM_IMAGE: ClassVar["ThresholdPaletteWithCustomEnum"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ThresholdPaletteWithCustomEnum.CUSTOM_BG = ThresholdPaletteWithCustomEnum("custom_bg")
ThresholdPaletteWithCustomEnum.CUSTOM_TEXT = ThresholdPaletteWithCustomEnum("custom_text")
ThresholdPaletteWithCustomEnum.CUSTOM_IMAGE = ThresholdPaletteWithCustomEnum("custom_image")
