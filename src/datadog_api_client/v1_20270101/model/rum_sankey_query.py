# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class RumSankeyQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Rum Sankey Query.

        :param audience_filters: Audience Filters.
        :type audience_filters: AudienceFilters, optional

        :param data_source: Data source for the query.
        :type data_source: RumSourceSankeyQueryDataSource

        :param entries_per_step: Entries per step.
        :type entries_per_step: float, optional

        :param event_filter: Event filter.
        :type event_filter: str, optional

        :param join_keys: Rum Source Sankey Query Join Keys.
        :type join_keys: RumSourceSankeyQueryJoinKeys, optional

        :param mode: Display or operating mode.
        :type mode: RumSourceSankeyQueryMode

        :param number_of_steps: Maximum number of steps after the source. Default is 5 in the backend.
        :type number_of_steps: float, optional

        :param occurrences: Occurrence Filter.
        :type occurrences: OccurrenceFilter, optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param sampling: Rum Source Sankey Query Sampling.
        :type sampling: RumSourceSankeyQuerySampling, optional

        :param source: Determines the start of the sankey
        :type source: str

        :param subquery_id: Subquery id.
        :type subquery_id: str, optional

        :param target: Determines the end of the sankey
        :type target: str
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
        from datadog_api_client.v1_20270101.model.rum_source_sankey_query import RumSourceSankeyQuery
        from datadog_api_client.v1_20270101.model.rum_target_sankey_query import RumTargetSankeyQuery

        return {
            "oneOf": [
                RumSourceSankeyQuery,
                RumTargetSankeyQuery,
            ],
        }
