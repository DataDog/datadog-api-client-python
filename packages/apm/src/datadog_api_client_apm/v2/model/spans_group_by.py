# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_apm.v2.model.spans_group_by_histogram import SpansGroupByHistogram
    from datadog_api_client_apm.v2.model.spans_group_by_missing import SpansGroupByMissing
    from datadog_api_client_apm.v2.model.spans_aggregate_sort import SpansAggregateSort
    from datadog_api_client_apm.v2.model.spans_group_by_total import SpansGroupByTotal


class SpansGroupBy(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_apm.v2.model.spans_group_by_histogram import SpansGroupByHistogram
        from datadog_api_client_apm.v2.model.spans_group_by_missing import SpansGroupByMissing
        from datadog_api_client_apm.v2.model.spans_aggregate_sort import SpansAggregateSort
        from datadog_api_client_apm.v2.model.spans_group_by_total import SpansGroupByTotal

        return {
            "facet": (str,),
            "histogram": (SpansGroupByHistogram,),
            "limit": (int,),
            "missing": (SpansGroupByMissing,),
            "sort": (SpansAggregateSort,),
            "total": (SpansGroupByTotal,),
        }

    attribute_map = {
        "facet": "facet",
        "histogram": "histogram",
        "limit": "limit",
        "missing": "missing",
        "sort": "sort",
        "total": "total",
    }

    def __init__(
        self_,
        facet: str,
        histogram: Union[SpansGroupByHistogram, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        missing: Union[SpansGroupByMissing, str, float, UnsetType] = unset,
        sort: Union[SpansAggregateSort, UnsetType] = unset,
        total: Union[SpansGroupByTotal, bool, str, float, UnsetType] = unset,
        **kwargs,
    ):
        """
        A group by rule.

        :param facet: The name of the facet to use (required).
        :type facet: str

        :param histogram: Used to perform a histogram computation (only for measure facets).
            Note: At most 100 buckets are allowed, the number of buckets is (max - min)/interval.
        :type histogram: SpansGroupByHistogram, optional

        :param limit: The maximum buckets to return for this group by.
            A request can generate at most 10,000 groups. Nested ``group_by`` entries multiply, so the
            product of their limits must stay within that bound. For example, two entries with a limit of 100 each
            produce up to 10,000 groups. With a ``timeseries`` compute, the number of groups multiplied by
            the number of time buckets must not exceed 400,000.
        :type limit: int, optional

        :param missing: The value to use for spans that don't have the facet used to group by.
            Spans that lack the facet are left out of the results unless this is set.
            With several group-by entries, only spans that carry every facet without a ``missing`` value are counted,
            so a combined grouping can come back empty.
        :type missing: SpansGroupByMissing, optional

        :param sort: A sort rule. With ``type: alphabetical`` (the default), buckets are sorted by facet value
            and only ``order`` is allowed. With ``type: measure`` , buckets are sorted by a computed value:
            set ``aggregation`` , and set ``metric`` unless the aggregation is ``count``.
        :type sort: SpansAggregateSort, optional

        :param total: A resulting object to put the given computes in over all the matching records.
        :type total: SpansGroupByTotal, optional
        """
        if histogram is not unset:
            kwargs["histogram"] = histogram
        if limit is not unset:
            kwargs["limit"] = limit
        if missing is not unset:
            kwargs["missing"] = missing
        if sort is not unset:
            kwargs["sort"] = sort
        if total is not unset:
            kwargs["total"] = total
        super().__init__(kwargs)

        self_.facet = facet
