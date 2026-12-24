# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentStatusColor(ModelSimple):
    """
    The color used to display the status.

    :param value: Must be one of ["red", "amber", "orange", "yellow", "green", "purple", "grey"].
    :type value: str
    """

    allowed_values = {
        "red",
        "amber",
        "orange",
        "yellow",
        "green",
        "purple",
        "grey",
    }
    RED: ClassVar["IncidentStatusColor"]
    AMBER: ClassVar["IncidentStatusColor"]
    ORANGE: ClassVar["IncidentStatusColor"]
    YELLOW: ClassVar["IncidentStatusColor"]
    GREEN: ClassVar["IncidentStatusColor"]
    PURPLE: ClassVar["IncidentStatusColor"]
    GREY: ClassVar["IncidentStatusColor"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentStatusColor.RED = IncidentStatusColor("red")
IncidentStatusColor.AMBER = IncidentStatusColor("amber")
IncidentStatusColor.ORANGE = IncidentStatusColor("orange")
IncidentStatusColor.YELLOW = IncidentStatusColor("yellow")
IncidentStatusColor.GREEN = IncidentStatusColor("green")
IncidentStatusColor.PURPLE = IncidentStatusColor("purple")
IncidentStatusColor.GREY = IncidentStatusColor("grey")
