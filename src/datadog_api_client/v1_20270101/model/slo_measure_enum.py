# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SloMeasureEnum(ModelSimple):
    """
    Slo Measure Enum.

    :param value: Must be one of ["burn_rate", "error_budget_burndown", "error_budget_remaining", "slo_status"].
    :type value: str
    """

    allowed_values = {
        "burn_rate",
        "error_budget_burndown",
        "error_budget_remaining",
        "slo_status",
    }
    BURN_RATE: ClassVar["SloMeasureEnum"]
    ERROR_BUDGET_BURNDOWN: ClassVar["SloMeasureEnum"]
    ERROR_BUDGET_REMAINING: ClassVar["SloMeasureEnum"]
    SLO_STATUS: ClassVar["SloMeasureEnum"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SloMeasureEnum.BURN_RATE = SloMeasureEnum("burn_rate")
SloMeasureEnum.ERROR_BUDGET_BURNDOWN = SloMeasureEnum("error_budget_burndown")
SloMeasureEnum.ERROR_BUDGET_REMAINING = SloMeasureEnum("error_budget_remaining")
SloMeasureEnum.SLO_STATUS = SloMeasureEnum("slo_status")
