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
    from datadog_api_client_error_tracking.v2.model.issue_update_assignee_request_data import (
        IssueUpdateAssigneeRequestData,
    )


class IssueUpdateAssigneeRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_update_assignee_request_data import (
            IssueUpdateAssigneeRequestData,
        )

        return {
            "data": (IssueUpdateAssigneeRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IssueUpdateAssigneeRequestData, **kwargs):
        """
        Update issue assignee request payload.

        :param data: Update issue assignee request.
        :type data: IssueUpdateAssigneeRequestData
        """
        super().__init__(kwargs)

        self_.data = data
