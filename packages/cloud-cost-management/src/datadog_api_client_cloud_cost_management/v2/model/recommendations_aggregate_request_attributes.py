# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_compute import (
        RecommendationsAggregateCompute,
    )
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_group_by import (
        RecommendationsAggregateGroupBy,
    )
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_filter_request_scope import (
        RecommendationsFilterRequestScope,
    )


class RecommendationsAggregateRequestAttributes(ModelNormal):
    validations = {
        "computes": {
            "max_items": 10,
            "min_items": 1,
        },
        "group_by": {
            "max_items": 10,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_compute import (
            RecommendationsAggregateCompute,
        )
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_group_by import (
            RecommendationsAggregateGroupBy,
        )
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_filter_request_scope import (
            RecommendationsFilterRequestScope,
        )

        return {
            "computes": ([RecommendationsAggregateCompute],),
            "filter": (str,),
            "_from": (str,),
            "group_by": ([RecommendationsAggregateGroupBy],),
            "scope": (RecommendationsFilterRequestScope,),
            "to": (str,),
            "view": (str,),
        }

    attribute_map = {
        "computes": "computes",
        "filter": "filter",
        "_from": "from",
        "group_by": "group_by",
        "scope": "scope",
        "to": "to",
        "view": "view",
    }

    def __init__(
        self_,
        computes: List[RecommendationsAggregateCompute],
        filter: Union[str, UnsetType] = unset,
        _from: Union[str, UnsetType] = unset,
        group_by: Union[List[RecommendationsAggregateGroupBy], UnsetType] = unset,
        scope: Union[RecommendationsFilterRequestScope, UnsetType] = unset,
        to: Union[str, UnsetType] = unset,
        view: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The recommendations to aggregate, and what to compute over them.

        :param computes: Values to compute for each bucket. At least one is required, and at most 10 are supported.
        :type computes: [RecommendationsAggregateCompute]

        :param filter: Filter expression selecting the recommendations, as in ``SearchCostRecommendations``.
        :type filter: str, optional

        :param _from: Start of the time range to read, inclusive. Accepts an ISO 8601 date and time (for example,
            ``2026-11-30T12:00:00Z`` ; a time without an offset is UTC), a date ( ``2026-11-30`` , read as 00:00 UTC),
            a Unix timestamp, or date math. A number is a Unix timestamp in seconds when that is at most
            10 years after the current time, and in milliseconds otherwise. Date math starts from ``now`` , or
            from a timestamp followed by ``||`` (for example, ``2026-11-30||+12h`` ), and applies any number of
            ``+`` or ``-`` steps (for example, ``now-7d`` ) and ``/`` rounding steps (for example, ``now/d`` ), with the
            units ``y`` , ``M`` , ``w`` , ``d`` , ``h`` or ``H`` (hours), ``m`` , ``s`` , and ``ms``. A step number is at most
            2147483647, and smaller limits apply to some units. Rounding moves ``from`` back to the start of
            the unit. Times are resolved to the millisecond: a fractional time rounds up to the next
            millisecond, and ``meta.window`` shows the rounded range read. Times before 1970 or after 9999
            are rejected. Defaults to 1 day before ``to``. A 1-day range holds exactly one generation, so
            leave out both ``from`` and ``to`` to aggregate the current recommendations.
        :type _from: str, optional

        :param group_by: Fields to group by, outermost first. Each bucket has one value per field. Without ``group_by`` , the
            response has one bucket, or one per currency with a monetary compute, and none when no
            recommendations match.
        :type group_by: [RecommendationsAggregateGroupBy], optional

        :param scope: Recommendations scope. Defaults to ``ccm`` ; use ``experiment`` for experimental recommendations
            or ``*`` for both. An empty value is treated as ``ccm``.
        :type scope: RecommendationsFilterRequestScope, optional

        :param to: End of the time range to read, exclusive, in the same formats as ``from``. Rounding moves ``to``
            forward to the end of the unit. Defaults to now. ``from`` must be before ``to``. A range that holds
            no whole millisecond or no generation returns no buckets, with every compute in ``missing_computes``.
        :type to: str, optional

        :param view: Status view to aggregate: ``all`` , ``active`` (not dismissed), ``dismissed`` , ``open`` , ``in-progress`` , or
            ``completed``. Defaults to ``all``.
        :type view: str, optional
        """
        if filter is not unset:
            kwargs["filter"] = filter
        if _from is not unset:
            kwargs["_from"] = _from
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if scope is not unset:
            kwargs["scope"] = scope
        if to is not unset:
            kwargs["to"] = to
        if view is not unset:
            kwargs["view"] = view
        super().__init__(kwargs)

        self_.computes = computes
