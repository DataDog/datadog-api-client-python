# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class CompositeSourceSubQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Queries which can be used within the composite queries API as sub-queries
        These can be used as the right side of a joined query
        For example, a filter_query or an augment_query

        :param columns: Columns to display.
        :type columns: [ListColumn], optional

        :param compute: Aggregation computation configuration.
        :type compute: [AggregateCompute]

        :param compute_count: Compute count.
        :type compute_count: bool, optional

        :param data_source: Formula And Function Events Data Source.
        :type data_source: FormulaAndFunctionEventsDataSource

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [FormulaAndFunctionEventQueryGroupBy]

        :param indexes: List of indexes to query.
        :type indexes: [str], optional

        :param name: Name.
        :type name: str

        :param search: Search query configuration for events-platform queries.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional

        :param query_filter: A query string used to filter the table to a subset of its rows.
            This string would use the events-platform search grammar and the filter semantics would match that of the events filter system.
        :type query_filter: str, optional

        :param table_name: Table name.
        :type table_name: str

        :param accounts: Accounts.
        :type accounts: [AudienceFilterItem], optional

        :param segments: Segments.
        :type segments: [AudienceSegmentItem], optional

        :param users: Users.
        :type users: [AudienceFilterItem], optional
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
        from datadog_api_client.v1_20270101.model.composite_events_platform_sub_query_definition import (
            CompositeEventsPlatformSubQueryDefinition,
        )
        from datadog_api_client.v1_20270101.model.composite_referential_data_query import CompositeReferentialDataQuery
        from datadog_api_client.v1_20270101.model.composite_audience_filters_query import CompositeAudienceFiltersQuery

        return {
            "oneOf": [
                CompositeEventsPlatformSubQueryDefinition,
                CompositeReferentialDataQuery,
                CompositeAudienceFiltersQuery,
            ],
        }
