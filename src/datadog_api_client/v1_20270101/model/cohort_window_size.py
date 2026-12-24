# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CohortWindowSize(ModelSimple):
    """
    Alignment behavior by window type:
        - month is calendar aligned (months are not uniformly sized due to leap years, February, etc)
        - week is calendar aligned (starts on Monday), rather than using the same weekday as today
        - days are calculated relative to midnight

    :param value: Must be one of ["day", "week", "month"].
    :type value: str
    """

    allowed_values = {
        "day",
        "week",
        "month",
    }
    DAY: ClassVar["CohortWindowSize"]
    WEEK: ClassVar["CohortWindowSize"]
    MONTH: ClassVar["CohortWindowSize"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CohortWindowSize.DAY = CohortWindowSize("day")
CohortWindowSize.WEEK = CohortWindowSize("week")
CohortWindowSize.MONTH = CohortWindowSize("month")
