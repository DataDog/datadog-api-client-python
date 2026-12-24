# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TimeseriesXAxisDayDateFormat(ModelSimple):
    """
    Preset `date-fns` format strings for rendering day-resolution x-axis ticks
        (e.g. `Jun 6`). `auto` keeps the existing automatic day-format behavior.

    :param value: Must be one of ["auto", "MMM d", "MMM d, yyyy", "MM/dd/yyyy", "dd/MM/yyyy", "MMMM d, yyyy"].
    :type value: str
    """

    allowed_values = {
        "auto",
        "MMM d",
        "MMM d, yyyy",
        "MM/dd/yyyy",
        "dd/MM/yyyy",
        "MMMM d, yyyy",
    }
    AUTO: ClassVar["TimeseriesXAxisDayDateFormat"]
    MMM_D: ClassVar["TimeseriesXAxisDayDateFormat"]
    MMM_D__YYYY: ClassVar["TimeseriesXAxisDayDateFormat"]
    MM_DD_YYYY: ClassVar["TimeseriesXAxisDayDateFormat"]
    DD_MM_YYYY: ClassVar["TimeseriesXAxisDayDateFormat"]
    MMMM_D__YYYY: ClassVar["TimeseriesXAxisDayDateFormat"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TimeseriesXAxisDayDateFormat.AUTO = TimeseriesXAxisDayDateFormat("auto")
TimeseriesXAxisDayDateFormat.MMM_D = TimeseriesXAxisDayDateFormat("MMM d")
TimeseriesXAxisDayDateFormat.MMM_D__YYYY = TimeseriesXAxisDayDateFormat("MMM d, yyyy")
TimeseriesXAxisDayDateFormat.MM_DD_YYYY = TimeseriesXAxisDayDateFormat("MM/dd/yyyy")
TimeseriesXAxisDayDateFormat.DD_MM_YYYY = TimeseriesXAxisDayDateFormat("dd/MM/yyyy")
TimeseriesXAxisDayDateFormat.MMMM_D__YYYY = TimeseriesXAxisDayDateFormat("MMMM d, yyyy")
