# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorSummaryWidgetDefinitionDisplayFormat(ModelSimple):
    """
    Monitor Summary Widget Definition Display Format.

    :param value: Must be one of ["counts", "countsAndList", "list"].
    :type value: str
    """

    allowed_values = {
        "counts",
        "countsAndList",
        "list",
    }
    COUNTS: ClassVar["MonitorSummaryWidgetDefinitionDisplayFormat"]
    COUNTSANDLIST: ClassVar["MonitorSummaryWidgetDefinitionDisplayFormat"]
    LIST: ClassVar["MonitorSummaryWidgetDefinitionDisplayFormat"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorSummaryWidgetDefinitionDisplayFormat.COUNTS = MonitorSummaryWidgetDefinitionDisplayFormat("counts")
MonitorSummaryWidgetDefinitionDisplayFormat.COUNTSANDLIST = MonitorSummaryWidgetDefinitionDisplayFormat("countsAndList")
MonitorSummaryWidgetDefinitionDisplayFormat.LIST = MonitorSummaryWidgetDefinitionDisplayFormat("list")
