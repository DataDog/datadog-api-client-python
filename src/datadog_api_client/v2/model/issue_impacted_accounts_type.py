# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueImpactedAccountsType(ModelSimple):
    """
    Type of the object.

    :param value: If omitted defaults to "error_tracking_issue_impacted_accounts". Must be one of ["error_tracking_issue_impacted_accounts"].
    :type value: str
    """

    allowed_values = {
        "error_tracking_issue_impacted_accounts",
    }
    ERROR_TRACKING_ISSUE_IMPACTED_ACCOUNTS: ClassVar["IssueImpactedAccountsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueImpactedAccountsType.ERROR_TRACKING_ISSUE_IMPACTED_ACCOUNTS = IssueImpactedAccountsType(
    "error_tracking_issue_impacted_accounts"
)
