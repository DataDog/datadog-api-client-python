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
    from datadog_api_client.v2.model.muted_indicators_totals import MutedIndicatorsTotals


class MutedIndicatorsListMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.muted_indicators_totals import MutedIndicatorsTotals

        return {
            "has_more": (bool,),
            "total": (int,),
            "totals": (MutedIndicatorsTotals,),
        }

    attribute_map = {
        "has_more": "has_more",
        "total": "total",
        "totals": "totals",
    }

    def __init__(self_, has_more: bool, total: int, totals: MutedIndicatorsTotals, **kwargs):
        """
        Pagination metadata for the muted indicators list.

        :param has_more: Whether more results are available after this page.
        :type has_more: bool

        :param total: Number of indicators matching the query.
        :type total: int

        :param totals: Number of muted indicators matching the query, broken down by scope. An indicator muted both
            globally and by the organization counts toward ``all`` , ``global`` , and ``org``.
        :type totals: MutedIndicatorsTotals
        """
        super().__init__(kwargs)

        self_.has_more = has_more
        self_.total = total
        self_.totals = totals
