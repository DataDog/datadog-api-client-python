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
    from datadog_api_client_incident_response.v2.model.on_call_team_attributes import OnCallTeamAttributes
    from datadog_api_client_incident_response.v2.model.on_call_team_data_type import OnCallTeamDataType


class OnCallTeamData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.on_call_team_attributes import OnCallTeamAttributes
        from datadog_api_client_incident_response.v2.model.on_call_team_data_type import OnCallTeamDataType

        return {
            "attributes": (OnCallTeamAttributes,),
            "id": (str,),
            "type": (OnCallTeamDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: OnCallTeamAttributes, id: str, type: OnCallTeamDataType, **kwargs):
        """
        A team that has On-Call configured.

        :param attributes: Attributes of a team that has On-Call configured.
        :type attributes: OnCallTeamAttributes

        :param id: The team's unique identifier.
        :type id: str

        :param type: On-Call team resource type.
        :type type: OnCallTeamDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
