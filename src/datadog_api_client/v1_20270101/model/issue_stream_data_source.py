# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStreamDataSource(ModelSimple):
    """
    Data source for Error Tracking issue stream queries.

    :param value: Must be one of ["apm_issue_stream", "rum_issue_stream", "logs_issue_stream", "issue_stream"].
    :type value: str
    """

    allowed_values = {
        "apm_issue_stream",
        "rum_issue_stream",
        "logs_issue_stream",
        "issue_stream",
    }
    APM_ISSUE_STREAM: ClassVar["IssueStreamDataSource"]
    RUM_ISSUE_STREAM: ClassVar["IssueStreamDataSource"]
    LOGS_ISSUE_STREAM: ClassVar["IssueStreamDataSource"]
    ISSUE_STREAM: ClassVar["IssueStreamDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStreamDataSource.APM_ISSUE_STREAM = IssueStreamDataSource("apm_issue_stream")
IssueStreamDataSource.RUM_ISSUE_STREAM = IssueStreamDataSource("rum_issue_stream")
IssueStreamDataSource.LOGS_ISSUE_STREAM = IssueStreamDataSource("logs_issue_stream")
IssueStreamDataSource.ISSUE_STREAM = IssueStreamDataSource("issue_stream")
