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
    from datadog_api_client_incident_response.v2.model.override_relationships_schedule_data_type import (
        OverrideRelationshipsScheduleDataType,
    )


class OverrideRelationshipsScheduleData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.override_relationships_schedule_data_type import (
            OverrideRelationshipsScheduleDataType,
        )

        return {
            "id": (str,),
            "type": (OverrideRelationshipsScheduleDataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: OverrideRelationshipsScheduleDataType, **kwargs):
        """
        A reference to the schedule the override belongs to, containing the schedule's ID and resource type.

        :param id: The unique identifier of the schedule.
        :type id: str

        :param type: Indicates that the related resource is of type ``schedules``.
        :type type: OverrideRelationshipsScheduleDataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
