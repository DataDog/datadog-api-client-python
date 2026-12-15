# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_issue_watch_reason import (
        IssueStateChangeByIssueWatchReason,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_watch_condition import (
        IssueStateChangeWatchCondition,
    )


class IssueStateChangeByIssueWatchAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_issue_watch_reason import (
            IssueStateChangeByIssueWatchReason,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_watch_condition import (
            IssueStateChangeWatchCondition,
        )

        return {
            "created_at": (datetime,),
            "next": (IssueState,),
            "previous": (IssueState,),
            "reason": (IssueStateChangeByIssueWatchReason,),
            "watch": ([IssueStateChangeWatchCondition],),
        }

    attribute_map = {
        "created_at": "created_at",
        "next": "next",
        "previous": "previous",
        "reason": "reason",
        "watch": "watch",
    }

    def __init__(
        self_,
        created_at: datetime,
        next: IssueState,
        previous: IssueState,
        reason: IssueStateChangeByIssueWatchReason,
        watch: Union[List[IssueStateChangeWatchCondition], UnsetType] = unset,
        **kwargs,
    ):
        """
        A state change made by a snooze, when the snooze starts or when its conditions are met.

        :param created_at: Timestamp of the state change.
        :type created_at: datetime

        :param next: State of the issue
        :type next: IssueState

        :param previous: State of the issue
        :type previous: IssueState

        :param reason: Why the issue state changed.
        :type reason: IssueStateChangeByIssueWatchReason

        :param watch: Leaf conditions of the watch that were met, flattened out of ``ANY`` and ``ALL``.
            Present when the snooze ends and absent when it starts.
        :type watch: [IssueStateChangeWatchCondition], optional
        """
        if watch is not unset:
            kwargs["watch"] = watch
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.next = next
        self_.previous = previous
        self_.reason = reason
