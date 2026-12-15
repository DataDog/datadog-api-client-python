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
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_naive_reason import (
        IssueStateChangeByAutoResolveNaiveReason,
    )


class IssueStateChangeByAutoResolveNaiveAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_naive_reason import (
            IssueStateChangeByAutoResolveNaiveReason,
        )

        return {
            "created_at": (datetime,),
            "issue_last_seen": (datetime,),
            "issue_last_seen_version": (str,),
            "next": (IssueState,),
            "previous": (IssueState,),
            "reason": (IssueStateChangeByAutoResolveNaiveReason,),
        }

    attribute_map = {
        "created_at": "created_at",
        "issue_last_seen": "issue_last_seen",
        "issue_last_seen_version": "issue_last_seen_version",
        "next": "next",
        "previous": "previous",
        "reason": "reason",
    }

    def __init__(
        self_,
        created_at: datetime,
        next: IssueState,
        previous: IssueState,
        reason: IssueStateChangeByAutoResolveNaiveReason,
        issue_last_seen: Union[datetime, UnsetType] = unset,
        issue_last_seen_version: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A resolution made by Error Tracking
        because the issue stopped occurring, without checking which versions are running.

        :param created_at: Timestamp of the state change.
        :type created_at: datetime

        :param issue_last_seen: Timestamp of the last error of the issue before it was resolved.
        :type issue_last_seen: datetime, optional

        :param issue_last_seen_version: Version of the last error of the issue before it was resolved.
        :type issue_last_seen_version: str, optional

        :param next: State of the issue
        :type next: IssueState

        :param previous: State of the issue
        :type previous: IssueState

        :param reason: Why the issue state changed.
        :type reason: IssueStateChangeByAutoResolveNaiveReason
        """
        if issue_last_seen is not unset:
            kwargs["issue_last_seen"] = issue_last_seen
        if issue_last_seen_version is not unset:
            kwargs["issue_last_seen_version"] = issue_last_seen_version
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.next = next
        self_.previous = previous
        self_.reason = reason
