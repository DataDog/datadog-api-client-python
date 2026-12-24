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
    from datadog_api_client.v1_20270101.model.heatgrid_discrete_mode import HeatgridDiscreteMode
    from datadog_api_client.v1_20270101.model.heatgrid_preset_name import HeatgridPresetName
    from datadog_api_client.v1_20270101.model.heatgrid_color_source_preset import HeatgridColorSourcePreset


class HeatgridDiscreteConfigDiscrete2(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.heatgrid_discrete_mode import HeatgridDiscreteMode
        from datadog_api_client.v1_20270101.model.heatgrid_preset_name import HeatgridPresetName
        from datadog_api_client.v1_20270101.model.heatgrid_color_source_preset import HeatgridColorSourcePreset

        return {
            "mode": (HeatgridDiscreteMode,),
            "preset_name": (HeatgridPresetName,),
            "source": (HeatgridColorSourcePreset,),
        }

    attribute_map = {
        "mode": "mode",
        "preset_name": "preset_name",
        "source": "source",
    }

    def __init__(
        self_, mode: HeatgridDiscreteMode, preset_name: HeatgridPresetName, source: HeatgridColorSourcePreset, **kwargs
    ):
        """
        Heatgrid Discrete Config Discrete2.

        :param mode: Discrete color mode discriminator for heatgrids.
        :type mode: HeatgridDiscreteMode

        :param preset_name: Heatgrid Preset Name.
        :type preset_name: HeatgridPresetName

        :param source: Preset color source discriminator for heatgrids.
        :type source: HeatgridColorSourcePreset
        """
        super().__init__(kwargs)

        self_.mode = mode
        self_.preset_name = preset_name
        self_.source = source
