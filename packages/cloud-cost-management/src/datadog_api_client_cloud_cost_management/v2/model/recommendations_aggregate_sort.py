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
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_function import (
        RecommendationsAggregateFunction,
    )
    from datadog_api_client_cloud_cost_management.v2.model.query_sort_order import QuerySortOrder
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_sort_type import (
        RecommendationsAggregateSortType,
    )


class RecommendationsAggregateSort(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_function import (
            RecommendationsAggregateFunction,
        )
        from datadog_api_client_cloud_cost_management.v2.model.query_sort_order import QuerySortOrder
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_sort_type import (
            RecommendationsAggregateSortType,
        )

        return {
            "aggregation": (RecommendationsAggregateFunction,),
            "expression": (str,),
            "order": (QuerySortOrder,),
            "type": (RecommendationsAggregateSortType,),
        }

    attribute_map = {
        "aggregation": "aggregation",
        "expression": "expression",
        "order": "order",
        "type": "type",
    }

    def __init__(
        self_,
        aggregation: Union[RecommendationsAggregateFunction, UnsetType] = unset,
        expression: Union[str, UnsetType] = unset,
        order: Union[QuerySortOrder, UnsetType] = unset,
        type: Union[RecommendationsAggregateSortType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Order of the buckets of one ``group_by`` field. Without a sort, buckets are ordered alphabetically, in
        ascending order. A sort without ``order`` is descending.

        :param aggregation: Aggregation to compute. ``cardinality`` counts distinct values; ``pc75`` to ``pc99`` are percentiles.
        :type aggregation: RecommendationsAggregateFunction, optional

        :param expression: Field of the compute to sort by (only for ``type: measure`` ). ``aggregation`` and ``expression`` must
            match one of the request's computes; for ``count`` , the expression can be omitted.
        :type expression: str, optional

        :param order: Direction of sort.
        :type order: QuerySortOrder, optional

        :param type: ``alphabetical`` orders by the field's value; ``measure`` orders by one of the request's computes.
        :type type: RecommendationsAggregateSortType, optional
        """
        if aggregation is not unset:
            kwargs["aggregation"] = aggregation
        if expression is not unset:
            kwargs["expression"] = expression
        if order is not unset:
            kwargs["order"] = order
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
