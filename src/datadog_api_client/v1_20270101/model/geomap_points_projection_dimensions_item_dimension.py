# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GeomapPointsProjectionDimensionsItemDimension(ModelSimple):
    """
    Geomap Points Projection Dimensions Item Dimension.

    :param value: Must be one of ["color", "latitude", "longitude"].
    :type value: str
    """

    allowed_values = {
        "color",
        "latitude",
        "longitude",
    }
    COLOR: ClassVar["GeomapPointsProjectionDimensionsItemDimension"]
    LATITUDE: ClassVar["GeomapPointsProjectionDimensionsItemDimension"]
    LONGITUDE: ClassVar["GeomapPointsProjectionDimensionsItemDimension"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GeomapPointsProjectionDimensionsItemDimension.COLOR = GeomapPointsProjectionDimensionsItemDimension("color")
GeomapPointsProjectionDimensionsItemDimension.LATITUDE = GeomapPointsProjectionDimensionsItemDimension("latitude")
GeomapPointsProjectionDimensionsItemDimension.LONGITUDE = GeomapPointsProjectionDimensionsItemDimension("longitude")
