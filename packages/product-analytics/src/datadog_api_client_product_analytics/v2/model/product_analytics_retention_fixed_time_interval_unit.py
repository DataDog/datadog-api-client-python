# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ProductAnalyticsRetentionFixedTimeIntervalUnit(ModelSimple):
    """
    Time unit for a fixed-length retention interval.

    :param value: Must be one of ["day", "week", "month"].
    :type value: str
    """

    allowed_values = {
        "day",
        "week",
        "month",
    }
    DAY: ClassVar["ProductAnalyticsRetentionFixedTimeIntervalUnit"]
    WEEK: ClassVar["ProductAnalyticsRetentionFixedTimeIntervalUnit"]
    MONTH: ClassVar["ProductAnalyticsRetentionFixedTimeIntervalUnit"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ProductAnalyticsRetentionFixedTimeIntervalUnit.DAY = ProductAnalyticsRetentionFixedTimeIntervalUnit("day")
ProductAnalyticsRetentionFixedTimeIntervalUnit.WEEK = ProductAnalyticsRetentionFixedTimeIntervalUnit("week")
ProductAnalyticsRetentionFixedTimeIntervalUnit.MONTH = ProductAnalyticsRetentionFixedTimeIntervalUnit("month")
