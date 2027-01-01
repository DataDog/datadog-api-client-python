# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class CohortQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Cohort Query.

        :param data_source: Data source for the query.
        :type data_source: RumCohortQueryDataSource

        :param display_mode: Determine which numeric value to display
            Absolute: the raw count of sessions as an integer
            Percentage: The fraction of sessions relative to the first window in a cohort
        :type display_mode: DisplayMode

        :param inclusion_search: Inclusion search.
        :type inclusion_search: str

        :param return_search: Return search.
        :type return_search: str

        :param segment_id: Segment id.
        :type segment_id: str, optional

        :param window_size: Alignment behavior by window type:
            - month is calendar aligned (months are not uniformly sized due to leap years, February, etc)
            - week is calendar aligned (starts on Monday), rather than using the same weekday as today
            - days are calculated relative to midnight
        :type window_size: CohortWindowSize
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
        from datadog_api_client.v1_20270101.model.rum_cohort_query import RumCohortQuery
        from datadog_api_client.v1_20270101.model.product_analytics_cohort_query import ProductAnalyticsCohortQuery

        return {
            "oneOf": [
                RumCohortQuery,
                ProductAnalyticsCohortQuery,
            ],
        }
