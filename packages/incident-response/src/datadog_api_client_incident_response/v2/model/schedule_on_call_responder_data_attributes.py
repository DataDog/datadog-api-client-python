# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.schedule_target_position import ScheduleTargetPosition


class ScheduleOnCallResponderDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.schedule_target_position import ScheduleTargetPosition

        return {
            "position": (ScheduleTargetPosition,),
        }

    attribute_map = {
        "position": "position",
    }

    def __init__(self_, position: Union[ScheduleTargetPosition, UnsetType] = unset, **kwargs):
        """
        Attributes for one position's (previous, current, or next) group of on-call responder shifts.

        :param position: Specifies the position of a schedule target (example ``previous`` , ``current`` , or ``next`` ).
        :type position: ScheduleTargetPosition, optional
        """
        if position is not unset:
            kwargs["position"] = position
        super().__init__(kwargs)
