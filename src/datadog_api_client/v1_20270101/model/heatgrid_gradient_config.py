# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class HeatgridGradientConfig(ModelComposed):
    def __init__(self, **kwargs):
        """
        Continuous-gradient color configuration.

        ``source: 'preset'`` means "use the default colors and stop configuration
        of the named palette." ``source: 'custom'`` materializes the stops in the
        tile-def directly.

        :param mode: Gradient color mode discriminator for heatgrids.
        :type mode: HeatgridGradientMode

        :param source: Custom color source discriminator for heatgrids.
        :type source: HeatgridColorSourceCustom

        :param stops: Stops.
        :type stops: [HeatgridStop]

        :param preset_name: Heatgrid Preset Name.
        :type preset_name: HeatgridPresetName
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.heatgrid_gradient_config_gradient import (
            HeatgridGradientConfigGradient,
        )
        from datadog_api_client.v1_20270101.model.heatgrid_gradient_config_gradient2 import (
            HeatgridGradientConfigGradient2,
        )

        return {
            "oneOf": [
                HeatgridGradientConfigGradient,
                HeatgridGradientConfigGradient2,
            ],
        }
