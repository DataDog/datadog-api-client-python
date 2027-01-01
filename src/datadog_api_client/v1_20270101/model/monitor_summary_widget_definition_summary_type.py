# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorSummaryWidgetDefinitionSummaryType(ModelSimple):
    """
    Monitor Summary Widget Definition Summary Type.

    :param value: Must be one of ["groups", "monitors", "combined"].
    :type value: str
    """

    allowed_values = {
        "groups",
        "monitors",
        "combined",
    }
    GROUPS: ClassVar["MonitorSummaryWidgetDefinitionSummaryType"]
    MONITORS: ClassVar["MonitorSummaryWidgetDefinitionSummaryType"]
    COMBINED: ClassVar["MonitorSummaryWidgetDefinitionSummaryType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorSummaryWidgetDefinitionSummaryType.GROUPS = MonitorSummaryWidgetDefinitionSummaryType("groups")
MonitorSummaryWidgetDefinitionSummaryType.MONITORS = MonitorSummaryWidgetDefinitionSummaryType("monitors")
MonitorSummaryWidgetDefinitionSummaryType.COMBINED = MonitorSummaryWidgetDefinitionSummaryType("combined")
