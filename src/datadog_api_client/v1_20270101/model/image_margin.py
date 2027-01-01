# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ImageMargin(ModelSimple):
    """
    Image Margin.

    :param value: Must be one of ["", "sm", "md", "lg", "small", "large"].
    :type value: str
    """

    allowed_values = {
        "",
        "sm",
        "md",
        "lg",
        "small",
        "large",
    }
    NONE: ClassVar["ImageMargin"]
    SM: ClassVar["ImageMargin"]
    MD: ClassVar["ImageMargin"]
    LG: ClassVar["ImageMargin"]
    SMALL: ClassVar["ImageMargin"]
    LARGE: ClassVar["ImageMargin"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ImageMargin.NONE = ImageMargin("")
ImageMargin.SM = ImageMargin("sm")
ImageMargin.MD = ImageMargin("md")
ImageMargin.LG = ImageMargin("lg")
ImageMargin.SMALL = ImageMargin("small")
ImageMargin.LARGE = ImageMargin("large")
