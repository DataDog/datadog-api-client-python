# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.calendar_shift_unit import CalendarShiftUnit


class CalendarShift(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.calendar_shift_unit import CalendarShiftUnit

        return {
            "amount": (float,),
            "unit": (CalendarShiftUnit,),
        }

    attribute_map = {
        "amount": "amount",
        "unit": "unit",
    }

    def __init__(self_, amount: float, unit: CalendarShiftUnit, **kwargs):
        """
        Calendar Shift.

        :param amount: Amount.
        :type amount: float

        :param unit: Calendar Shift Unit.
        :type unit: CalendarShiftUnit
        """
        super().__init__(kwargs)

        self_.amount = amount
        self_.unit = unit
