# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class WidgetDisplayStyleDisplayStackedLegend(ModelSimple):
    """
    Widget Display Style Display Stacked Legend.

    :param value: Must be one of ["none", "inline", "automatic"].
    :type value: str
    """

    allowed_values = {
        "none",
        "inline",
        "automatic",
    }
    NONE: ClassVar["WidgetDisplayStyleDisplayStackedLegend"]
    INLINE: ClassVar["WidgetDisplayStyleDisplayStackedLegend"]
    AUTOMATIC: ClassVar["WidgetDisplayStyleDisplayStackedLegend"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


WidgetDisplayStyleDisplayStackedLegend.NONE = WidgetDisplayStyleDisplayStackedLegend("none")
WidgetDisplayStyleDisplayStackedLegend.INLINE = WidgetDisplayStyleDisplayStackedLegend("inline")
WidgetDisplayStyleDisplayStackedLegend.AUTOMATIC = WidgetDisplayStyleDisplayStackedLegend("automatic")
