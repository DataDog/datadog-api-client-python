# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DisplayMode(ModelSimple):
    """
    Determine which numeric value to display
        Absolute: the raw count of sessions as an integer
        Percentage: The fraction of sessions relative to the first window in a cohort

    :param value: Must be one of ["percentage", "absolute"].
    :type value: str
    """

    allowed_values = {
        "percentage",
        "absolute",
    }
    PERCENTAGE: ClassVar["DisplayMode"]
    ABSOLUTE: ClassVar["DisplayMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DisplayMode.PERCENTAGE = DisplayMode("percentage")
DisplayMode.ABSOLUTE = DisplayMode("absolute")
