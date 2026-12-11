# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_undetected_recommendations_reason import (
        IssueStateChangeByAutoResolveUndetectedRecommendationsReason,
    )


class IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_undetected_recommendations_reason import (
            IssueStateChangeByAutoResolveUndetectedRecommendationsReason,
        )

        return {
            "created_at": (datetime,),
            "next": (IssueState,),
            "previous": (IssueState,),
            "reason": (IssueStateChangeByAutoResolveUndetectedRecommendationsReason,),
        }

    attribute_map = {
        "created_at": "created_at",
        "next": "next",
        "previous": "previous",
        "reason": "reason",
    }

    def __init__(
        self_,
        created_at: datetime,
        next: IssueState,
        previous: IssueState,
        reason: IssueStateChangeByAutoResolveUndetectedRecommendationsReason,
        **kwargs,
    ):
        """
        A resolution made by Error Tracking
        because the recommendation behind the issue is no longer detected.

        :param created_at: Timestamp of the state change.
        :type created_at: datetime

        :param next: State of the issue
        :type next: IssueState

        :param previous: State of the issue
        :type previous: IssueState

        :param reason: Why the issue state changed.
        :type reason: IssueStateChangeByAutoResolveUndetectedRecommendationsReason
        """
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.next = next
        self_.previous = previous
        self_.reason = reason
