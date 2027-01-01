# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.widget_legend_type_none import WidgetLegendTypeNone


class SunburstKnownLegendNone(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_legend_type_none import WidgetLegendTypeNone

        return {
            "type": (WidgetLegendTypeNone,),
        }

    attribute_map = {
        "type": "type",
    }

    def __init__(self_, type: WidgetLegendTypeNone, **kwargs):
        """
        Sunburst Known Legend None.

        :param type: Hidden legend type discriminator.
        :type type: WidgetLegendTypeNone
        """
        super().__init__(kwargs)

        self_.type = type
