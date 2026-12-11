# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class JiraAccountStatus(ModelSimple):
    """
    Status of the OAuth 2.0 connection for a Jira account. Only present for accounts connected with OAuth 2.0.

    :param value: Must be one of ["active", "error", "pending", "unspecified"].
    :type value: str
    """

    allowed_values = {
        "active",
        "error",
        "pending",
        "unspecified",
    }
    ACTIVE: ClassVar["JiraAccountStatus"]
    ERROR: ClassVar["JiraAccountStatus"]
    PENDING: ClassVar["JiraAccountStatus"]
    UNSPECIFIED: ClassVar["JiraAccountStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


JiraAccountStatus.ACTIVE = JiraAccountStatus("active")
JiraAccountStatus.ERROR = JiraAccountStatus("error")
JiraAccountStatus.PENDING = JiraAccountStatus("pending")
JiraAccountStatus.UNSPECIFIED = JiraAccountStatus("unspecified")
