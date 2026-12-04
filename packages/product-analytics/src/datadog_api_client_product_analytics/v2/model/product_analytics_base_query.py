# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class ProductAnalyticsBaseQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        A query definition discriminated by the ``data_source`` field.
        Use ``product_analytics`` for standard event queries, or
        ``product_analytics_occurrence`` for occurrence-filtered queries.

        :param data_source: The data source identifier.
        :type data_source: ProductAnalyticsEventQueryDataSource

        :param search: Search parameters for an event query.
        :type search: ProductAnalyticsEventSearch
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_product_analytics.v2.model.product_analytics_event_query import (
            ProductAnalyticsEventQuery,
        )
        from datadog_api_client_product_analytics.v2.model.product_analytics_occurrence_query import (
            ProductAnalyticsOccurrenceQuery,
        )

        return {
            "oneOf": [
                ProductAnalyticsEventQuery,
                ProductAnalyticsOccurrenceQuery,
            ],
        }
