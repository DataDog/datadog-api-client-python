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
    from datadog_api_client_error_tracking.v2.model.issue_add_team_owner_request_data import (
        IssueAddTeamOwnerRequestData,
    )


class IssueAddTeamOwnerRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_add_team_owner_request_data import (
            IssueAddTeamOwnerRequestData,
        )

        return {
            "data": (IssueAddTeamOwnerRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IssueAddTeamOwnerRequestData, **kwargs):
        """
        Request body that names the team to add as an owner of an issue.

        :param data: Resource identifier of the team to add.
        :type data: IssueAddTeamOwnerRequestData
        """
        super().__init__(kwargs)

        self_.data = data
