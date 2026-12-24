# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
    from datadog_api_client.v1_20270101.model.list_stream_query import ListStreamQuery
    from datadog_api_client.v1_20270101.model.list_stream_response_format import ListStreamResponseFormat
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


class ListStreamWidgetRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.list_stream_column import ListStreamColumn
        from datadog_api_client.v1_20270101.model.list_stream_query import ListStreamQuery
        from datadog_api_client.v1_20270101.model.list_stream_response_format import ListStreamResponseFormat

        return {
            "columns": ([ListStreamColumn],),
            "query": (ListStreamQuery,),
            "response_format": (ListStreamResponseFormat,),
        }

    attribute_map = {
        "columns": "columns",
        "query": "query",
        "response_format": "response_format",
    }

    def __init__(
        self_,
        columns: List[ListStreamColumn],
        query: Union[
            ListStreamQuery,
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
        response_format: ListStreamResponseFormat,
        **kwargs,
    ):
        """
        Event-list request for a list stream widget.

        :param columns: Columns to display.
        :type columns: [ListStreamColumn]

        :param query: Query union for event-list stream widget requests.
        :type query: ListStreamQuery

        :param response_format: Event list response format discriminator.
        :type response_format: ListStreamResponseFormat
        """
        super().__init__(kwargs)

        self_.columns = columns
        self_.query = query
        self_.response_format = response_format
