# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.issue_impacted_accounts import IssueImpactedAccounts
    from datadog_api_client.v2.model.issue_impacted_meta import IssueImpactedMeta


class IssueImpactedAccountsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.issue_impacted_accounts import IssueImpactedAccounts
        from datadog_api_client.v2.model.issue_impacted_meta import IssueImpactedMeta

        return {
            "data": (IssueImpactedAccounts,),
            "meta": (IssueImpactedMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: IssueImpactedAccounts, meta: IssueImpactedMeta, **kwargs):
        """
        Response containing the accounts affected by an error tracking issue.

        :param data: The accounts affected by an issue over the requested time window.
        :type data: IssueImpactedAccounts

        :param meta: Pagination metadata of the affected accounts or users.
        :type meta: IssueImpactedMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
