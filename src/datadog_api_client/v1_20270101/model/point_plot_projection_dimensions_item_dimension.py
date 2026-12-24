# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class PointPlotProjectionDimensionsItemDimension(ModelSimple):
    """
    Point Plot Projection Dimensions Item Dimension.

    :param value: Must be one of ["group", "time", "y", "radius"].
    :type value: str
    """

    allowed_values = {
        "group",
        "time",
        "y",
        "radius",
    }
    GROUP: ClassVar["PointPlotProjectionDimensionsItemDimension"]
    TIME: ClassVar["PointPlotProjectionDimensionsItemDimension"]
    Y: ClassVar["PointPlotProjectionDimensionsItemDimension"]
    RADIUS: ClassVar["PointPlotProjectionDimensionsItemDimension"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


PointPlotProjectionDimensionsItemDimension.GROUP = PointPlotProjectionDimensionsItemDimension("group")
PointPlotProjectionDimensionsItemDimension.TIME = PointPlotProjectionDimensionsItemDimension("time")
PointPlotProjectionDimensionsItemDimension.Y = PointPlotProjectionDimensionsItemDimension("y")
PointPlotProjectionDimensionsItemDimension.RADIUS = PointPlotProjectionDimensionsItemDimension("radius")
