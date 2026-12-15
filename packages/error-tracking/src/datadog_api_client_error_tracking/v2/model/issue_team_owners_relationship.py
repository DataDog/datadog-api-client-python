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
    from datadog_api_client_error_tracking.v2.model.issue_team_reference import IssueTeamReference


class IssueTeamOwnersRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_team_reference import IssueTeamReference

        return {
            "data": ([IssueTeamReference],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[IssueTeamReference], **kwargs):
        """
        Relationship between the issue and teams.

        :param data: Array of teams that own the issue. The team that owns the issue's ``service`` is not listed; look it up in the
            Software Catalog.
        :type data: [IssueTeamReference]
        """
        super().__init__(kwargs)

        self_.data = data
