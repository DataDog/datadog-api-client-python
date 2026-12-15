# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_fleet_automation.v2.model.fleet_schedule_create import FleetScheduleCreate


class FleetScheduleCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_fleet_automation.v2.model.fleet_schedule_create import FleetScheduleCreate

        return {
            "data": (FleetScheduleCreate,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: FleetScheduleCreate, **kwargs):
        """
        Request payload for creating a new schedule.

        :param data: Data for creating a new schedule.
        :type data: FleetScheduleCreate
        """
        super().__init__(kwargs)

        self_.data = data
