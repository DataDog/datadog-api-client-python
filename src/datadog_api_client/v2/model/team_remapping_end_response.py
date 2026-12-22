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
    from datadog_api_client.v2.model.team_remapping import TeamRemapping


class TeamRemappingEndResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.team_remapping import TeamRemapping

        return {
            "data": (TeamRemapping,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: TeamRemapping, **kwargs):
        """
        Response containing an ended team remapping.

        :param data: A team handle remapping resource.
        :type data: TeamRemapping
        """
        super().__init__(kwargs)

        self_.data = data
