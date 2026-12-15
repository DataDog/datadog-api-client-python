# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
    from datadog_api_client_error_tracking.v2.model.issue_state_change_pull_request import IssueStateChangePullRequest
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_pull_request_link_reason import (
        IssueStateChangeByPullRequestLinkReason,
    )


class IssueStateChangeByPullRequestLinkAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
        from datadog_api_client_error_tracking.v2.model.issue_state_change_pull_request import (
            IssueStateChangePullRequest,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_pull_request_link_reason import (
            IssueStateChangeByPullRequestLinkReason,
        )

        return {
            "created_at": (datetime,),
            "next": (IssueState,),
            "previous": (IssueState,),
            "pull_request": (IssueStateChangePullRequest,),
            "reason": (IssueStateChangeByPullRequestLinkReason,),
        }

    attribute_map = {
        "created_at": "created_at",
        "next": "next",
        "previous": "previous",
        "pull_request": "pull_request",
        "reason": "reason",
    }

    def __init__(
        self_,
        created_at: datetime,
        next: IssueState,
        previous: IssueState,
        reason: IssueStateChangeByPullRequestLinkReason,
        pull_request: Union[IssueStateChangePullRequest, UnsetType] = unset,
        **kwargs,
    ):
        """
        A state change caused by a pull request linked to the issue, such as the merge of a fix.

        :param created_at: Timestamp of the state change.
        :type created_at: datetime

        :param next: State of the issue
        :type next: IssueState

        :param previous: State of the issue
        :type previous: IssueState

        :param pull_request: The pull request event that changed the state.
        :type pull_request: IssueStateChangePullRequest, optional

        :param reason: Why the issue state changed.
        :type reason: IssueStateChangeByPullRequestLinkReason
        """
        if pull_request is not unset:
            kwargs["pull_request"] = pull_request
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.next = next
        self_.previous = previous
        self_.reason = reason
