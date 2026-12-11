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
    from datadog_api_client_error_tracking.v2.model.issue_state_change_pull_request_event import (
        IssueStateChangePullRequestEvent,
    )


class IssueStateChangePullRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state_change_pull_request_event import (
            IssueStateChangePullRequestEvent,
        )

        return {
            "event": (IssueStateChangePullRequestEvent,),
            "id": (str,),
            "url": (str,),
        }

    attribute_map = {
        "event": "event",
        "id": "id",
        "url": "url",
    }

    def __init__(self_, event: IssueStateChangePullRequestEvent, id: str, url: str, **kwargs):
        """
        The pull request event that changed the state.

        :param event: What happened to the pull request.
        :type event: IssueStateChangePullRequestEvent

        :param id: Pull request identifier.
        :type id: str

        :param url: URL of the pull request.
        :type url: str
        """
        super().__init__(kwargs)

        self_.event = event
        self_.id = id
        self_.url = url
