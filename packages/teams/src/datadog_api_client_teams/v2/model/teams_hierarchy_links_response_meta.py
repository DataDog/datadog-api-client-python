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
    from datadog_api_client_teams.v2.model.teams_hierarchy_links_response_meta_page import (
        TeamsHierarchyLinksResponseMetaPage,
    )


class TeamsHierarchyLinksResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_teams.v2.model.teams_hierarchy_links_response_meta_page import (
            TeamsHierarchyLinksResponseMetaPage,
        )

        return {
            "page": (TeamsHierarchyLinksResponseMetaPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: Union[TeamsHierarchyLinksResponseMetaPage, UnsetType] = unset, **kwargs):
        """
        Metadata that is included in the response when querying the team hierarchy links

        :param page: Metadata related to paging information that is included in the response when querying the team hierarchy links
        :type page: TeamsHierarchyLinksResponseMetaPage, optional
        """
        if page is not unset:
            kwargs["page"] = page
        super().__init__(kwargs)
