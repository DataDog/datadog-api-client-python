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
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_version_aware_reason import (
        IssueStateChangeByRegressionVersionAwareReason,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_regression import IssueStateChangeRegression


class IssueStateChangeByRegressionVersionAwareAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state import IssueState
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_version_aware_reason import (
            IssueStateChangeByRegressionVersionAwareReason,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_regression import IssueStateChangeRegression

        return {
            "created_at": (datetime,),
            "next": (IssueState,),
            "previous": (IssueState,),
            "reason": (IssueStateChangeByRegressionVersionAwareReason,),
            "regression": (IssueStateChangeRegression,),
        }

    attribute_map = {
        "created_at": "created_at",
        "next": "next",
        "previous": "previous",
        "reason": "reason",
        "regression": "regression",
    }

    def __init__(
        self_,
        created_at: datetime,
        next: IssueState,
        previous: IssueState,
        reason: IssueStateChangeByRegressionVersionAwareReason,
        regression: Union[IssueStateChangeRegression, UnsetType] = unset,
        **kwargs,
    ):
        """
        A reopening made by Error Tracking
        because the resolved issue occurred again, taking versions into account.

        :param created_at: Timestamp of the state change.
        :type created_at: datetime

        :param next: State of the issue
        :type next: IssueState

        :param previous: State of the issue
        :type previous: IssueState

        :param reason: Why the issue state changed.
        :type reason: IssueStateChangeByRegressionVersionAwareReason

        :param regression: The regression that reopened the issue.
        :type regression: IssueStateChangeRegression, optional
        """
        if regression is not unset:
            kwargs["regression"] = regression
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.next = next
        self_.previous = previous
        self_.reason = reason
