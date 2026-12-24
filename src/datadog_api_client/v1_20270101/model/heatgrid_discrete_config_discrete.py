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
    from datadog_api_client.v1_20270101.model.heatgrid_bin import HeatgridBin
    from datadog_api_client.v1_20270101.model.heatgrid_discrete_mode import HeatgridDiscreteMode
    from datadog_api_client.v1_20270101.model.heatgrid_color_source_custom import HeatgridColorSourceCustom


class HeatgridDiscreteConfigDiscrete(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.heatgrid_bin import HeatgridBin
        from datadog_api_client.v1_20270101.model.heatgrid_discrete_mode import HeatgridDiscreteMode
        from datadog_api_client.v1_20270101.model.heatgrid_color_source_custom import HeatgridColorSourceCustom

        return {
            "bins": ([HeatgridBin],),
            "mode": (HeatgridDiscreteMode,),
            "source": (HeatgridColorSourceCustom,),
        }

    attribute_map = {
        "bins": "bins",
        "mode": "mode",
        "source": "source",
    }

    def __init__(
        self_, bins: List[HeatgridBin], mode: HeatgridDiscreteMode, source: HeatgridColorSourceCustom, **kwargs
    ):
        """
        Heatgrid Discrete Config Discrete.

        :param bins: Bins.
        :type bins: [HeatgridBin]

        :param mode: Discrete color mode discriminator for heatgrids.
        :type mode: HeatgridDiscreteMode

        :param source: Custom color source discriminator for heatgrids.
        :type source: HeatgridColorSourceCustom
        """
        super().__init__(kwargs)

        self_.bins = bins
        self_.mode = mode
        self_.source = source
