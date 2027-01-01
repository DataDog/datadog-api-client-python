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
    from datadog_api_client.v1_20270101.model.widget_legend_type_automatic import WidgetLegendTypeAutomatic


class ScatterPlotLegendTypeAutomatic(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_legend_type_automatic import WidgetLegendTypeAutomatic

        return {
            "type": (WidgetLegendTypeAutomatic,),
        }

    attribute_map = {
        "type": "type",
    }

    def __init__(self_, type: WidgetLegendTypeAutomatic, **kwargs):
        """
        Scatter Plot Legend Type Automatic.

        :param type: Automatic legend type discriminator.
        :type type: WidgetLegendTypeAutomatic
        """
        super().__init__(kwargs)

        self_.type = type
