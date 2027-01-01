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
    from datadog_api_client.v1_20270101.model.widget_display_style_display_stacked_legend import (
        WidgetDisplayStyleDisplayStackedLegend,
    )
    from datadog_api_client.v1_20270101.model.widget_display_style_display_stacked_type import (
        WidgetDisplayStyleDisplayStackedType,
    )


class WidgetDisplayStyleDisplayStacked(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.widget_display_style_display_stacked_legend import (
            WidgetDisplayStyleDisplayStackedLegend,
        )
        from datadog_api_client.v1_20270101.model.widget_display_style_display_stacked_type import (
            WidgetDisplayStyleDisplayStackedType,
        )

        return {
            "legend": (WidgetDisplayStyleDisplayStackedLegend,),
            "type": (WidgetDisplayStyleDisplayStackedType,),
        }

    attribute_map = {
        "legend": "legend",
        "type": "type",
    }

    def __init__(
        self_,
        type: WidgetDisplayStyleDisplayStackedType,
        legend: Union[WidgetDisplayStyleDisplayStackedLegend, UnsetType] = unset,
        **kwargs,
    ):
        """
        Widget Display Style Display Stacked.

        :param legend: Widget Display Style Display Stacked Legend.
        :type legend: WidgetDisplayStyleDisplayStackedLegend, optional

        :param type: Type discriminator.
        :type type: WidgetDisplayStyleDisplayStackedType
        """
        if legend is not unset:
            kwargs["legend"] = legend
        super().__init__(kwargs)

        self_.type = type
