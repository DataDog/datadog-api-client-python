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
    from datadog_api_client_error_tracking.v2.model.issue_team_reference_meta import IssueTeamReferenceMeta
    from datadog_api_client_error_tracking.v2.model.issue_team_type import IssueTeamType


class IssueTeamReference(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_team_reference_meta import IssueTeamReferenceMeta
        from datadog_api_client_error_tracking.v2.model.issue_team_type import IssueTeamType

        return {
            "id": (str,),
            "meta": (IssueTeamReferenceMeta,),
            "type": (IssueTeamType,),
        }

    attribute_map = {
        "id": "id",
        "meta": "meta",
        "type": "type",
    }

    def __init__(self_, id: str, type: IssueTeamType, meta: Union[IssueTeamReferenceMeta, UnsetType] = unset, **kwargs):
        """
        A team that owns the issue.

        :param id: Team identifier.
        :type id: str

        :param meta: Details of the team's ownership of the issue.
        :type meta: IssueTeamReferenceMeta, optional

        :param type: Type of the object.
        :type type: IssueTeamType
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
