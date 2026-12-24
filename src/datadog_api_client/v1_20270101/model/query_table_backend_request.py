# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class QueryTableBackendRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Query Table Backend Request.

        :param aggregator: Widget Aggregator.
        :type aggregator: WidgetAggregator, optional

        :param alias: The column name (defaults to the metric name).
        :type alias: str, optional

        :param cell_display_mode: A list of display modes for each table column.
        :type cell_display_mode: [CellDisplayModeOption], optional

        :param conditional_formats: Conditional formatting rules.
        :type conditional_formats: [ThresholdFormattingRule], optional

        :param limit: For metric queries, the number of lines to show in the table. Only one request should have this property.
        :type limit: float, optional

        :param order: Query Sort Order.
        :type order: QuerySortOrder, optional

        :param q: Widget query. Deprecated - Use `queries` and `formulas` instead.
        :type q: str

        :param text_formats: List of text formats for columns produced by tags.
        :type text_formats: [[TextFormattingRule]], optional

        :param log_query: Log Query Definition.
        :type log_query: LogQueryDefinition

        :param apm_query: Log Query Definition.
        :type apm_query: LogQueryDefinition

        :param network_query: Log Query Definition.
        :type network_query: LogQueryDefinition

        :param rum_query: Log Query Definition.
        :type rum_query: LogQueryDefinition

        :param security_query: Log Query Definition.
        :type security_query: LogQueryDefinition

        :param event_query: Log Query Definition.
        :type event_query: LogQueryDefinition

        :param profile_metrics_query: Log Query Definition.
        :type profile_metrics_query: LogQueryDefinition

        :param audit_query: Log Query Definition.
        :type audit_query: LogQueryDefinition

        :param apm_stats_query: Apm Stats Query.
        :type apm_stats_query: ApmStatsQuery

        :param formulas: List of formulas that operate on queries.
        :type formulas: [TableFormula], optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Scalar response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatScalar

        :param sort: Scalar Formula Sort.
        :type sort: ScalarFormulaSort, optional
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
        from datadog_api_client.v1_20270101.model.query_table_backend_request_q import QueryTableBackendRequestQ
        from datadog_api_client.v1_20270101.model.query_table_backend_request_log_query import (
            QueryTableBackendRequestLogQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_apm_query import (
            QueryTableBackendRequestApmQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_network_query import (
            QueryTableBackendRequestNetworkQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_rum_query import (
            QueryTableBackendRequestRumQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_security_query import (
            QueryTableBackendRequestSecurityQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_event_query import (
            QueryTableBackendRequestEventQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_profile_metrics_query import (
            QueryTableBackendRequestProfileMetricsQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_audit_query import (
            QueryTableBackendRequestAuditQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_apm_stats_query import (
            QueryTableBackendRequestApmStatsQuery,
        )
        from datadog_api_client.v1_20270101.model.query_table_backend_request_table_formula import (
            QueryTableBackendRequestTableFormula,
        )

        return {
            "oneOf": [
                QueryTableBackendRequestQ,
                QueryTableBackendRequestLogQuery,
                QueryTableBackendRequestApmQuery,
                QueryTableBackendRequestNetworkQuery,
                QueryTableBackendRequestRumQuery,
                QueryTableBackendRequestSecurityQuery,
                QueryTableBackendRequestEventQuery,
                QueryTableBackendRequestProfileMetricsQuery,
                QueryTableBackendRequestAuditQuery,
                QueryTableBackendRequestApmStatsQuery,
                QueryTableBackendRequestTableFormula,
            ],
        }
