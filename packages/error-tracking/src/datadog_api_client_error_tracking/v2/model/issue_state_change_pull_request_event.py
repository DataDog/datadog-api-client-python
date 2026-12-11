# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangePullRequestEvent(ModelSimple):
    """
    What happened to the pull request.

    :param value: Must be one of ["linked", "unlinked", "merged", "closed", "reopened"].
    :type value: str
    """

    allowed_values = {
        "linked",
        "unlinked",
        "merged",
        "closed",
        "reopened",
    }
    LINKED: ClassVar["IssueStateChangePullRequestEvent"]
    UNLINKED: ClassVar["IssueStateChangePullRequestEvent"]
    MERGED: ClassVar["IssueStateChangePullRequestEvent"]
    CLOSED: ClassVar["IssueStateChangePullRequestEvent"]
    REOPENED: ClassVar["IssueStateChangePullRequestEvent"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangePullRequestEvent.LINKED = IssueStateChangePullRequestEvent("linked")
IssueStateChangePullRequestEvent.UNLINKED = IssueStateChangePullRequestEvent("unlinked")
IssueStateChangePullRequestEvent.MERGED = IssueStateChangePullRequestEvent("merged")
IssueStateChangePullRequestEvent.CLOSED = IssueStateChangePullRequestEvent("closed")
IssueStateChangePullRequestEvent.REOPENED = IssueStateChangePullRequestEvent("reopened")
