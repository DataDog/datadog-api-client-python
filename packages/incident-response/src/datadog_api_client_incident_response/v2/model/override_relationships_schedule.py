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
    from datadog_api_client_incident_response.v2.model.override_relationships_schedule_data import (
        OverrideRelationshipsScheduleData,
    )


class OverrideRelationshipsSchedule(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.override_relationships_schedule_data import (
            OverrideRelationshipsScheduleData,
        )

        return {
            "data": (OverrideRelationshipsScheduleData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: OverrideRelationshipsScheduleData, **kwargs):
        """
        Defines the relationship between an override and the schedule it belongs to.

        :param data: A reference to the schedule the override belongs to, containing the schedule's ID and resource type.
        :type data: OverrideRelationshipsScheduleData
        """
        super().__init__(kwargs)

        self_.data = data
