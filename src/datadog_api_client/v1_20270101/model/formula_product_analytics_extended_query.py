# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.audience_filters import AudienceFilters
    from datadog_api_client.v1_20270101.model.product_analytics_compute import ProductAnalyticsCompute
    from datadog_api_client.v1_20270101.model.formula_product_analytics_extended_query_data_source import (
        FormulaProductAnalyticsExtendedQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
    from datadog_api_client.v1_20270101.model.formula_product_analytics_extended_query_indexes_item import (
        FormulaProductAnalyticsExtendedQueryIndexesItem,
    )
    from datadog_api_client.v1_20270101.model.base_product_analytics_query import BaseProductAnalyticsQuery
    from datadog_api_client.v1_20270101.model.product_analytics_event_query import ProductAnalyticsEventQuery
    from datadog_api_client.v1_20270101.model.product_analytics_event_occurrence_query import (
        ProductAnalyticsEventOccurrenceQuery,
    )


class FormulaProductAnalyticsExtendedQuery(ModelNormal):
    validations = {
        "indexes": {
            "max_items": 1,
            "min_items": 1,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.audience_filters import AudienceFilters
        from datadog_api_client.v1_20270101.model.product_analytics_compute import ProductAnalyticsCompute
        from datadog_api_client.v1_20270101.model.formula_product_analytics_extended_query_data_source import (
            FormulaProductAnalyticsExtendedQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.product_analytics_group_by import ProductAnalyticsGroupBy
        from datadog_api_client.v1_20270101.model.formula_product_analytics_extended_query_indexes_item import (
            FormulaProductAnalyticsExtendedQueryIndexesItem,
        )
        from datadog_api_client.v1_20270101.model.base_product_analytics_query import BaseProductAnalyticsQuery

        return {
            "audience_filters": (AudienceFilters,),
            "compute": (ProductAnalyticsCompute,),
            "data_source": (FormulaProductAnalyticsExtendedQueryDataSource,),
            "group_by": ([ProductAnalyticsGroupBy],),
            "indexes": ([FormulaProductAnalyticsExtendedQueryIndexesItem],),
            "name": (str,),
            "query": (BaseProductAnalyticsQuery,),
        }

    attribute_map = {
        "audience_filters": "audience_filters",
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "indexes": "indexes",
        "name": "name",
        "query": "query",
    }

    def __init__(
        self_,
        compute: ProductAnalyticsCompute,
        data_source: FormulaProductAnalyticsExtendedQueryDataSource,
        name: str,
        query: Union[BaseProductAnalyticsQuery, ProductAnalyticsEventQuery, ProductAnalyticsEventOccurrenceQuery],
        audience_filters: Union[AudienceFilters, UnsetType] = unset,
        group_by: Union[List[ProductAnalyticsGroupBy], UnsetType] = unset,
        indexes: Union[List[FormulaProductAnalyticsExtendedQueryIndexesItem], UnsetType] = unset,
        **kwargs,
    ):
        """
        Product Analytics extended query supporting labeled actions and audience filters.

        :param audience_filters: Audience Filters.
        :type audience_filters: AudienceFilters, optional

        :param compute: Product Analytics Compute.
        :type compute: ProductAnalyticsCompute

        :param data_source: Data source for the query.
        :type data_source: FormulaProductAnalyticsExtendedQueryDataSource

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [ProductAnalyticsGroupBy], optional

        :param indexes: List of indexes to query.
        :type indexes: [FormulaProductAnalyticsExtendedQueryIndexesItem], optional

        :param name: the variable name that will be used in a formula
        :type name: str

        :param query: Base query union for Product Analytics Extended
            Supports standard event queries and occurrence-based queries
        :type query: BaseProductAnalyticsQuery
        """
        if audience_filters is not unset:
            kwargs["audience_filters"] = audience_filters
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if indexes is not unset:
            kwargs["indexes"] = indexes
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
        self_.name = name
        self_.query = query
