# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorSummaryWidgetDefinitionLastTriggeredFormat(ModelSimple):
    """
    Monitor Summary Widget Definition Last Triggered Format.

    :param value: Must be one of ["both", "relative", "absolute"].
    :type value: str
    """

    allowed_values = {
        "both",
        "relative",
        "absolute",
    }
    BOTH: ClassVar["MonitorSummaryWidgetDefinitionLastTriggeredFormat"]
    RELATIVE: ClassVar["MonitorSummaryWidgetDefinitionLastTriggeredFormat"]
    ABSOLUTE: ClassVar["MonitorSummaryWidgetDefinitionLastTriggeredFormat"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorSummaryWidgetDefinitionLastTriggeredFormat.BOTH = MonitorSummaryWidgetDefinitionLastTriggeredFormat("both")
MonitorSummaryWidgetDefinitionLastTriggeredFormat.RELATIVE = MonitorSummaryWidgetDefinitionLastTriggeredFormat(
    "relative"
)
MonitorSummaryWidgetDefinitionLastTriggeredFormat.ABSOLUTE = MonitorSummaryWidgetDefinitionLastTriggeredFormat(
    "absolute"
)
