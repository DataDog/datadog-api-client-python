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
    from datadog_api_client_incident_response.v2.model.schedule_on_call_responders_data_relationships_responders_data_items_type import (
        ScheduleOnCallRespondersDataRelationshipsRespondersDataItemsType,
    )


class ScheduleOnCallRespondersDataRelationshipsRespondersDataItems(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.schedule_on_call_responders_data_relationships_responders_data_items_type import (
            ScheduleOnCallRespondersDataRelationshipsRespondersDataItemsType,
        )

        return {
            "id": (str,),
            "type": (ScheduleOnCallRespondersDataRelationshipsRespondersDataItemsType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: ScheduleOnCallRespondersDataRelationshipsRespondersDataItemsType, **kwargs):
        """
        Represents a reference to one position's (previous, current, or next) responder group.

        :param id: Unique identifier of the responder group.
        :type id: str

        :param type: Identifies the resource type for a responder group linked to a schedule's on-call responders lookup.
        :type type: ScheduleOnCallRespondersDataRelationshipsRespondersDataItemsType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
