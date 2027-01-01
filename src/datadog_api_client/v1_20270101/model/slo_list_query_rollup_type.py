# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SloListQueryRollupType(ModelSimple):
    """
    Type discriminator.

    :param value: Must be one of ["day", "week", "month"].
    :type value: str
    """

    allowed_values = {
        "day",
        "week",
        "month",
    }
    DAY: ClassVar["SloListQueryRollupType"]
    WEEK: ClassVar["SloListQueryRollupType"]
    MONTH: ClassVar["SloListQueryRollupType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SloListQueryRollupType.DAY = SloListQueryRollupType("day")
SloListQueryRollupType.WEEK = SloListQueryRollupType("week")
SloListQueryRollupType.MONTH = SloListQueryRollupType("month")
