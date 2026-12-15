# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class IssueIncluded(ModelComposed):
    def __init__(self, **kwargs):
        """
        An array of related resources, returned when the ``include`` query parameter is used.

        :param attributes: Object containing the information of a case.
        :type attributes: IssueCaseAttributes

        :param id: Case identifier.
        :type id: str

        :param relationships: Resources related to a case.
        :type relationships: IssueCaseRelationships, optional

        :param type: Type of the object.
        :type type: IssueCaseResourceType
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
        from datadog_api_client_error_tracking.v2.model.issue_case import IssueCase
        from datadog_api_client_error_tracking.v2.model.issue_user import IssueUser
        from datadog_api_client_error_tracking.v2.model.issue_team import IssueTeam
        from datadog_api_client_error_tracking.v2.model.issue_pull_request import IssuePullRequest
        from datadog_api_client_error_tracking.v2.model.issue_watch import IssueWatch
        from datadog_api_client_error_tracking.v2.model.issue_sample import IssueSample
        from datadog_api_client_error_tracking.v2.model.issue_state_change import IssueStateChange

        return {
            "oneOf": [
                IssueCase,
                IssueUser,
                IssueTeam,
                IssuePullRequest,
                IssueWatch,
                IssueSample,
                IssueStateChange,
            ],
        }
