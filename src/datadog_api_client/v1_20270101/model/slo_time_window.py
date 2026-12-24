# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SloTimeWindow(ModelSimple):
    """
    Time window over which to evaluate the SLO to get its value.
        Note that this isn't the same as the time window for the graph; this means that for each data point in the SLO history, the SLO is evaluated for the time range ending at the time of the data point

    :param value: Must be one of ["7d", "30d", "90d"].
    :type value: str
    """

    allowed_values = {
        "7d",
        "30d",
        "90d",
    }
    SEVEN_D: ClassVar["SloTimeWindow"]
    THIRTY_D: ClassVar["SloTimeWindow"]
    NINETY_D: ClassVar["SloTimeWindow"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SloTimeWindow.SEVEN_D = SloTimeWindow("7d")
SloTimeWindow.THIRTY_D = SloTimeWindow("30d")
SloTimeWindow.NINETY_D = SloTimeWindow("90d")
