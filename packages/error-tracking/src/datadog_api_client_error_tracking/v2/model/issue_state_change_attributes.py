# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class IssueStateChangeAttributes(ModelComposed):
    def __init__(self, **kwargs):
        """
        Object containing the information of a state change. Its ``reason`` explains why the state changed and
        determines which other attributes are present.

        :param created_at: Timestamp of the state change.
        :type created_at: datetime

        :param next: State of the issue
        :type next: IssueState

        :param previous: State of the issue
        :type previous: IssueState

        :param reason: Why the issue state changed.
        :type reason: IssueStateChangeByUnknownReason

        :param issue_last_seen: Timestamp of the last error of the issue before it was resolved.
        :type issue_last_seen: datetime, optional

        :param issue_last_seen_version: Version of the last error of the issue before it was resolved.
        :type issue_last_seen_version: str, optional

        :param regression: The regression that reopened the issue.
        :type regression: IssueStateChangeRegression, optional

        :param watch: Leaf conditions of the watch that were met, flattened out of `ANY` and `ALL`.
            Present when the snooze ends and absent when it starts.
        :type watch: [IssueStateChangeWatchCondition], optional

        :param pull_request: The pull request event that changed the state.
        :type pull_request: IssueStateChangePullRequest, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_unknown_attributes import (
            IssueStateChangeByUnknownAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_user_attributes import (
            IssueStateChangeByUserAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_public_api_attributes import (
            IssueStateChangeByPublicApiAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_bits_error_tracking_attributes import (
            IssueStateChangeByBitsErrorTrackingAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_assignment_attributes import (
            IssueStateChangeByAssignmentAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_creation_attributes import (
            IssueStateChangeByCaseCreationAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_sync_attributes import (
            IssueStateChangeByCaseSyncAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_undetected_recommendations_attributes import (
            IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_naive_attributes import (
            IssueStateChangeByAutoResolveNaiveAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_version_aware_attributes import (
            IssueStateChangeByAutoResolveVersionAwareAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_naive_attributes import (
            IssueStateChangeByRegressionNaiveAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_version_aware_attributes import (
            IssueStateChangeByRegressionVersionAwareAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_issue_watch_attributes import (
            IssueStateChangeByIssueWatchAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_by_pull_request_link_attributes import (
            IssueStateChangeByPullRequestLinkAttributes,
        )

        return {
            "oneOf": [
                IssueStateChangeByUnknownAttributes,
                IssueStateChangeByUserAttributes,
                IssueStateChangeByPublicApiAttributes,
                IssueStateChangeByBitsErrorTrackingAttributes,
                IssueStateChangeByAssignmentAttributes,
                IssueStateChangeByCaseCreationAttributes,
                IssueStateChangeByCaseSyncAttributes,
                IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes,
                IssueStateChangeByAutoResolveNaiveAttributes,
                IssueStateChangeByAutoResolveVersionAwareAttributes,
                IssueStateChangeByRegressionNaiveAttributes,
                IssueStateChangeByRegressionVersionAwareAttributes,
                IssueStateChangeByIssueWatchAttributes,
                IssueStateChangeByPullRequestLinkAttributes,
            ],
        }
