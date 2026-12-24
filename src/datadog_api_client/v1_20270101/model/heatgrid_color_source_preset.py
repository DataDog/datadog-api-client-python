# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class HeatgridColorSourcePreset(ModelSimple):
    """
    Preset color source discriminator for heatgrids.

    :param value: If omitted defaults to "preset". Must be one of ["preset"].
    :type value: str
    """

    allowed_values = {
        "preset",
    }
    PRESET: ClassVar["HeatgridColorSourcePreset"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


HeatgridColorSourcePreset.PRESET = HeatgridColorSourcePreset("preset")
