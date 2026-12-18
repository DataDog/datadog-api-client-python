# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.issue_impacted_account import IssueImpactedAccount
    from datadog_api_client.v2.model.issue_impacted_segment import IssueImpactedSegment


class IssueImpactedAccountsAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.issue_impacted_account import IssueImpactedAccount
        from datadog_api_client.v2.model.issue_impacted_segment import IssueImpactedSegment

        return {
            "accounts": ([IssueImpactedAccount],),
            "distinct_count": (int,),
            "error_count": (int,),
            "segments": ([IssueImpactedSegment],),
            "segments_unavailable": (bool,),
            "truncated": (bool,),
        }

    attribute_map = {
        "accounts": "accounts",
        "distinct_count": "distinct_count",
        "error_count": "error_count",
        "segments": "segments",
        "segments_unavailable": "segments_unavailable",
        "truncated": "truncated",
    }

    def __init__(
        self_,
        accounts: List[IssueImpactedAccount],
        distinct_count: int,
        error_count: int,
        segments: List[IssueImpactedSegment],
        segments_unavailable: bool,
        truncated: bool,
        **kwargs,
    ):
        """
        The accounts affected by the issue in the time window, from the errors' ``account.id`` attribute. Errors
        without an account aren't counted.

        :param accounts: The ``page[size]`` accounts with the most errors, then up to 10,000 more accounts of the requested
            segments, most errors first. With ``filter[segment_only]`` , only accounts of the requested segments, up to
            ``page[size]``.
        :type accounts: [IssueImpactedAccount]

        :param distinct_count: Exact number of distinct accounts affected by the issue in the time window.
        :type distinct_count: int

        :param error_count: Number of the issue's error events tied to an account. An error reported by several sources, such as an
            APM span and a log, counts once per source.
        :type error_count: int

        :param segments: One entry per requested segment found in the organization, in the requested order, including segments
            without affected accounts. Empty without ``filter[segment_ids]`` or ``filter[segment_names]`` , or when
            ``segments_unavailable`` is true.
        :type segments: [IssueImpactedSegment]

        :param segments_unavailable: Whether segment data couldn't be retrieved, for example because Product Analytics isn't enabled for the
            organization. The accounts are still listed, with empty ``segment_ids``.
        :type segments_unavailable: bool

        :param truncated: Whether the list omits affected accounts that it could include, because it reached its size limit. With
            ``filter[segment_only]`` , only accounts of the requested segments count.
        :type truncated: bool
        """
        super().__init__(kwargs)

        self_.accounts = accounts
        self_.distinct_count = distinct_count
        self_.error_count = error_count
        self_.segments = segments
        self_.segments_unavailable = segments_unavailable
        self_.truncated = truncated
