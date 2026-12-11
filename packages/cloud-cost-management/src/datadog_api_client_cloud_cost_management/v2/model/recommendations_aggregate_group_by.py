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
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_sort import (
        RecommendationsAggregateSort,
    )


class RecommendationsAggregateGroupBy(ModelNormal):
    validations = {
        "limit": {
            "inclusive_maximum": 10000,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_aggregate_sort import (
            RecommendationsAggregateSort,
        )

        return {
            "expression": (str,),
            "limit": (int,),
            "missing": (str,),
            "sort": (RecommendationsAggregateSort,),
            "total": (bool,),
        }

    attribute_map = {
        "expression": "expression",
        "limit": "limit",
        "missing": "missing",
        "sort": "sort",
        "total": "total",
    }

    def __init__(
        self_,
        expression: str,
        limit: Union[int, UnsetType] = unset,
        missing: Union[str, UnsetType] = unset,
        sort: Union[RecommendationsAggregateSort, UnsetType] = unset,
        total: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        A field to group recommendations by.

        :param expression: Field to group by: ``@a.b`` for an attribute or a bare name for a tag (for example, ``team`` ). Group by
            ``@cloud_provider`` along with ``@resource_type`` , because a resource type name isn't unique across
            cloud providers.
        :type expression: str

        :param limit: Maximum number of buckets of this field within each bucket of the fields before it. The product
            of the limits of all fields can't exceed 10,000. With a monetary compute, the buckets are also
            grouped by currency with a limit of 5 (6 when a field has ``total`` ), so the product of the other
            limits can't exceed 2,000 (1,666).
        :type limit: int, optional

        :param missing: The value to group recommendations under when they don't have the field. Can't be ``__TOTAL__`` ,
            which labels total buckets.
        :type missing: str, optional

        :param sort: Order of the buckets of one ``group_by`` field. Without a sort, buckets are ordered alphabetically, in
            ascending order. A sort without ``order`` is descending.
        :type sort: RecommendationsAggregateSort, optional

        :param total: If true, adds buckets with the value ``__TOTAL__`` for this field, holding the computes over all of
            its values. With a timeseries compute, only the first ``group_by`` field can have ``total``.
        :type total: bool, optional
        """
        if limit is not unset:
            kwargs["limit"] = limit
        if missing is not unset:
            kwargs["missing"] = missing
        if sort is not unset:
            kwargs["sort"] = sort
        if total is not unset:
            kwargs["total"] = total
        super().__init__(kwargs)

        self_.expression = expression
