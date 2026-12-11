# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.on_call_team_data import OnCallTeamData


class OnCallTeamsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.on_call_team_data import OnCallTeamData

        return {
            "data": ([OnCallTeamData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[OnCallTeamData], **kwargs):
        """
        Response containing the teams that have On-Call configured.

        :param data: The teams that have On-Call configured.
        :type data: [OnCallTeamData]
        """
        super().__init__(kwargs)

        self_.data = data
