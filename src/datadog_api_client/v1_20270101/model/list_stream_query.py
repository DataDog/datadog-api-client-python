# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ListStreamQuery(ModelComposed):
    def __init__(self, **kwargs):
        """
        Query union for event-list stream widget requests.

        :param cross_org_uuids: Source organization UUIDs for cross-organization queries.
        :type cross_org_uuids: [str], optional

        :param data_source: Union of the data sources that can be used by the List Stream widget, which use events platform tracks for storage.
            These are supported by the EventPlatformStream widget
        :type data_source: EventPlatformStreamDataSource

        :param indexes: List of indexes to query.
        :type indexes: [str], optional

        :param query_snapshot: When true, the query rewriter also queries snapshot data alongside live data.
        :type query_snapshot: bool, optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param sort: List Stream Sort.
        :type sort: ListStreamSort, optional

        :param storage: Storage Type.
        :type storage: StorageType, optional

        :param calculated_fields: Calculated fields derived from event attributes.
        :type calculated_fields: [EventsCalculatedField], optional

        :param context: Used to support view-in-context on the events stream
        :type context: EventsContext, optional

        :param extractions: Extractions.
        :type extractions: [EventsDataExtraction], optional

        :param clustering_pattern_field_path: Specifies the field for logs pattern clustering. Usable only with logs_pattern_stream.
        :type clustering_pattern_field_path: str, optional

        :param group_by: Group-by configuration for logs pattern streams (up to 4 items).
        :type group_by: [EventPatternGroupBy], optional

        :param compute: Compute configuration for the List Stream Widget. Compute can be used only with the logs_transaction_stream (from 1 to 5 items) list stream source.
        :type compute: [LogsTransactionCompute], optional

        :param end_query_string: End query string.
        :type end_query_string: str, optional

        :param start_query_string: Start query string.
        :type start_query_string: str, optional

        :param version: Logs Transaction Stream Query Version.
        :type version: LogsTransactionStreamQueryVersion, optional

        :param semantic_mode: Semantic mode for metrics queries.
            - `native`: Only include data matching the metric name specified in the query.
            - `combined`: Include data for the named metric as well as equivalent metrics from other naming schemes (such as OpenTelemetry).
        :type semantic_mode: FormulaSemanticMode, optional

        :param event_size: Size to use to display an event.
        :type event_size: WidgetEventSize, optional

        :param custom_service_tags: Software Catalog service tags as `key:value`: OR within a key, AND across keys
        :type custom_service_tags: [str], optional

        :param env: Environment name.
        :type env: str, optional

        :param priorities: Return only recommendations in the given priority buckets
        :type priorities: [str], optional

        :param recommendation_types: Return only recommendations of the given types (insight subtypes)
        :type recommendation_types: [str], optional

        :param services: Services.
        :type services: [str], optional

        :param statuses: Return only recommendations with the given issue states
        :type statuses: [str], optional

        :param teams: Teams.
        :type teams: [str], optional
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
        from datadog_api_client.v1_20270101.model.events_platform_list_stream_query import EventsPlatformListStreamQuery
        from datadog_api_client.v1_20270101.model.logs_stream_query import LogsStreamQuery
        from datadog_api_client.v1_20270101.model.logs_pattern_stream_query import LogsPatternStreamQuery
        from datadog_api_client.v1_20270101.model.logs_transaction_stream_query import LogsTransactionStreamQuery
        from datadog_api_client.v1_20270101.model.audit_stream_query import AuditStreamQuery
        from datadog_api_client.v1_20270101.model.trace_stream_query import TraceStreamQuery
        from datadog_api_client.v1_20270101.model.indexed_list_stream_query import IndexedListStreamQuery
        from datadog_api_client.v1_20270101.model.event_stream_query import EventStreamQuery
        from datadog_api_client.v1_20270101.model.pattern_list_stream_query import PatternListStreamQuery
        from datadog_api_client.v1_20270101.model.rum_stream_query import RumStreamQuery
        from datadog_api_client.v1_20270101.model.basic_list_stream_query import BasicListStreamQuery
        from datadog_api_client.v1_20270101.model.apm_recommendations_stream_query import ApmRecommendationsStreamQuery
        from datadog_api_client.v1_20270101.model.dora_list_stream_query import DoraListStreamQuery

        return {
            "oneOf": [
                EventsPlatformListStreamQuery,
                LogsStreamQuery,
                LogsPatternStreamQuery,
                LogsTransactionStreamQuery,
                AuditStreamQuery,
                TraceStreamQuery,
                IndexedListStreamQuery,
                EventStreamQuery,
                PatternListStreamQuery,
                RumStreamQuery,
                BasicListStreamQuery,
                ApmRecommendationsStreamQuery,
                DoraListStreamQuery,
            ],
        }
