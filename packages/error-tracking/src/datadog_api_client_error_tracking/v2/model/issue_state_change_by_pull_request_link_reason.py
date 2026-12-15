# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeByPullRequestLinkReason(ModelSimple):
    """
    Why the issue state changed.

    :param value: If omitted defaults to "PULL_REQUEST_LINK". Must be one of ["PULL_REQUEST_LINK"].
    :type value: str
    """

    allowed_values = {
        "PULL_REQUEST_LINK",
    }
    PULL_REQUEST_LINK: ClassVar["IssueStateChangeByPullRequestLinkReason"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeByPullRequestLinkReason.PULL_REQUEST_LINK = IssueStateChangeByPullRequestLinkReason("PULL_REQUEST_LINK")
