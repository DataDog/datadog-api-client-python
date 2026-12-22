# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.team_remapping import TeamRemapping
    from datadog_api_client.v2.model.team_remappings_response_links import TeamRemappingsResponseLinks
    from datadog_api_client.v2.model.team_remappings_response_meta import TeamRemappingsResponseMeta


class TeamRemappingsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.team_remapping import TeamRemapping
        from datadog_api_client.v2.model.team_remappings_response_links import TeamRemappingsResponseLinks
        from datadog_api_client.v2.model.team_remappings_response_meta import TeamRemappingsResponseMeta

        return {
            "data": ([TeamRemapping],),
            "links": (TeamRemappingsResponseLinks,),
            "meta": (TeamRemappingsResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_, data: List[TeamRemapping], links: TeamRemappingsResponseLinks, meta: TeamRemappingsResponseMeta, **kwargs
    ):
        """
        Response containing a paginated list of team remappings.

        :param data: List of team remappings matching the filters.
        :type data: [TeamRemapping]

        :param links: Pagination links for listing team remappings. Unavailable links are omitted.
        :type links: TeamRemappingsResponseLinks

        :param meta: Metadata for a paginated list of team remappings.
        :type meta: TeamRemappingsResponseMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
