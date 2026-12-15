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
    from datadog_api_client_error_tracking.v2.model.issue_team_ownership_reason import IssueTeamOwnershipReason


class IssueTeamReferenceMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_team_ownership_reason import IssueTeamOwnershipReason

        return {
            "reason": (IssueTeamOwnershipReason,),
        }

    attribute_map = {
        "reason": "reason",
    }

    def __init__(self_, reason: IssueTeamOwnershipReason, **kwargs):
        """
        Details of the team's ownership of the issue.

        :param reason: Why the team owns the issue: ``manual`` when a user added it, ``codeowners`` from the repository's CODEOWNERS file,
            or ``attribute`` from the ``team`` attribute of the issue's errors.
        :type reason: IssueTeamOwnershipReason
        """
        super().__init__(kwargs)

        self_.reason = reason
