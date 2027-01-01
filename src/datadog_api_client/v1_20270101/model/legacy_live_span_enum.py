# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LegacyLiveSpanEnum(ModelSimple):
    """
    Legacy Live Span Enum.

    :param value: Must be one of ["global", "alert", "full_week", "full_month", "week_to_date", "month_to_date", "year_to_date"].
    :type value: str
    """

    allowed_values = {
        "global",
        "alert",
        "full_week",
        "full_month",
        "week_to_date",
        "month_to_date",
        "year_to_date",
    }
    GLOBAL: ClassVar["LegacyLiveSpanEnum"]
    ALERT: ClassVar["LegacyLiveSpanEnum"]
    FULL_WEEK: ClassVar["LegacyLiveSpanEnum"]
    FULL_MONTH: ClassVar["LegacyLiveSpanEnum"]
    WEEK_TO_DATE: ClassVar["LegacyLiveSpanEnum"]
    MONTH_TO_DATE: ClassVar["LegacyLiveSpanEnum"]
    YEAR_TO_DATE: ClassVar["LegacyLiveSpanEnum"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LegacyLiveSpanEnum.GLOBAL = LegacyLiveSpanEnum("global")
LegacyLiveSpanEnum.ALERT = LegacyLiveSpanEnum("alert")
LegacyLiveSpanEnum.FULL_WEEK = LegacyLiveSpanEnum("full_week")
LegacyLiveSpanEnum.FULL_MONTH = LegacyLiveSpanEnum("full_month")
LegacyLiveSpanEnum.WEEK_TO_DATE = LegacyLiveSpanEnum("week_to_date")
LegacyLiveSpanEnum.MONTH_TO_DATE = LegacyLiveSpanEnum("month_to_date")
LegacyLiveSpanEnum.YEAR_TO_DATE = LegacyLiveSpanEnum("year_to_date")
