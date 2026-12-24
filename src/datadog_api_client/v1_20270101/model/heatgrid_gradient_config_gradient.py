# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.heatgrid_gradient_mode import HeatgridGradientMode
    from datadog_api_client.v1_20270101.model.heatgrid_color_source_custom import HeatgridColorSourceCustom
    from datadog_api_client.v1_20270101.model.heatgrid_stop import HeatgridStop


class HeatgridGradientConfigGradient(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.heatgrid_gradient_mode import HeatgridGradientMode
        from datadog_api_client.v1_20270101.model.heatgrid_color_source_custom import HeatgridColorSourceCustom
        from datadog_api_client.v1_20270101.model.heatgrid_stop import HeatgridStop

        return {
            "mode": (HeatgridGradientMode,),
            "source": (HeatgridColorSourceCustom,),
            "stops": ([HeatgridStop],),
        }

    attribute_map = {
        "mode": "mode",
        "source": "source",
        "stops": "stops",
    }

    def __init__(
        self_, mode: HeatgridGradientMode, source: HeatgridColorSourceCustom, stops: List[HeatgridStop], **kwargs
    ):
        """
        Heatgrid Gradient Config Gradient.

        :param mode: Gradient color mode discriminator for heatgrids.
        :type mode: HeatgridGradientMode

        :param source: Custom color source discriminator for heatgrids.
        :type source: HeatgridColorSourceCustom

        :param stops: Stops.
        :type stops: [HeatgridStop]
        """
        super().__init__(kwargs)

        self_.mode = mode
        self_.source = source
        self_.stops = stops
