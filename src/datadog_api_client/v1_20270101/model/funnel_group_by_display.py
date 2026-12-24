# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FunnelGroupByDisplay(ModelSimple):
    """
    Defines how group-by are displayed in the funnel with a steps viz
        - stacked: the group-by are displayed on a single bar on top of each other
        - side_by_side: the group-by are displayed as a side-by-side bar chart for each step

    :param value: Must be one of ["stacked", "side_by_side"].
    :type value: str
    """

    allowed_values = {
        "stacked",
        "side_by_side",
    }
    STACKED: ClassVar["FunnelGroupByDisplay"]
    SIDE_BY_SIDE: ClassVar["FunnelGroupByDisplay"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FunnelGroupByDisplay.STACKED = FunnelGroupByDisplay("stacked")
FunnelGroupByDisplay.SIDE_BY_SIDE = FunnelGroupByDisplay("side_by_side")
