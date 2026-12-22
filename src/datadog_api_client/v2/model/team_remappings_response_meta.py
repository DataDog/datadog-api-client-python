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
    from datadog_api_client.v2.model.team_remappings_response_meta_page import TeamRemappingsResponseMetaPage


class TeamRemappingsResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.team_remappings_response_meta_page import TeamRemappingsResponseMetaPage

        return {
            "page": (TeamRemappingsResponseMetaPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: TeamRemappingsResponseMetaPage, **kwargs):
        """
        Metadata for a paginated list of team remappings.

        :param page: Offset-limit pagination metadata for team remappings.
        :type page: TeamRemappingsResponseMetaPage
        """
        super().__init__(kwargs)

        self_.page = page
