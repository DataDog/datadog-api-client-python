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
    from datadog_api_client.v1_20270101.model.product_analytics_event_query_data_source import (
        ProductAnalyticsEventQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_search import (
        FormulaAndFunctionEventQueryDefinitionSearch,
    )


class ProductAnalyticsEventQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.product_analytics_event_query_data_source import (
            ProductAnalyticsEventQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_search import (
            FormulaAndFunctionEventQueryDefinitionSearch,
        )

        return {
            "data_source": (ProductAnalyticsEventQueryDataSource,),
            "search": (FormulaAndFunctionEventQueryDefinitionSearch,),
        }

    attribute_map = {
        "data_source": "data_source",
        "search": "search",
    }

    def __init__(
        self_,
        data_source: ProductAnalyticsEventQueryDataSource,
        search: FormulaAndFunctionEventQueryDefinitionSearch,
        **kwargs,
    ):
        """
        Product Analytics Event Query.

        :param data_source: Data source for the query.
        :type data_source: ProductAnalyticsEventQueryDataSource

        :param search: Search query configuration for events-platform queries.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch
        """
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.search = search
