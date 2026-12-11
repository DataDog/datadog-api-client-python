# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_dashboards.v1.model.list_stream_column import ListStreamColumn
    from datadog_api_client_dashboards.v1.model.widget_conditional_format import WidgetConditionalFormat
    from datadog_api_client_dashboards.v1.model.widget_formula import WidgetFormula
    from datadog_api_client_dashboards.v1.model.log_query_definition import LogQueryDefinition
    from datadog_api_client_dashboards.v1.model.formula_and_function_query_definition import (
        FormulaAndFunctionQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.list_stream_query import ListStreamQuery
    from datadog_api_client_dashboards.v1.model.formula_and_function_response_format import (
        FormulaAndFunctionResponseFormat,
    )
    from datadog_api_client_dashboards.v1.model.widget_sort_by import WidgetSortBy
    from datadog_api_client_dashboards.v1.model.geomap_widget_request_style import GeomapWidgetRequestStyle
    from datadog_api_client_dashboards.v1.model.table_widget_text_format_rule import TableWidgetTextFormatRule
    from datadog_api_client_dashboards.v1.model.formula_and_function_metric_query_definition import (
        FormulaAndFunctionMetricQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_event_query_definition import (
        FormulaAndFunctionEventQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_process_query_definition import (
        FormulaAndFunctionProcessQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_apm_dependency_stats_query_definition import (
        FormulaAndFunctionApmDependencyStatsQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_apm_resource_stats_query_definition import (
        FormulaAndFunctionApmResourceStatsQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_apm_metrics_query_definition import (
        FormulaAndFunctionApmMetricsQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_slo_query_definition import (
        FormulaAndFunctionSLOQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_cloud_cost_query_definition import (
        FormulaAndFunctionCloudCostQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_product_analytics_extended_query_definition import (
        FormulaAndFunctionProductAnalyticsExtendedQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_user_journey_query_definition import (
        FormulaAndFunctionUserJourneyQueryDefinition,
    )
    from datadog_api_client_dashboards.v1.model.formula_and_function_retention_query_definition import (
        FormulaAndFunctionRetentionQueryDefinition,
    )


class GeomapWidgetRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_dashboards.v1.model.list_stream_column import ListStreamColumn
        from datadog_api_client_dashboards.v1.model.widget_conditional_format import WidgetConditionalFormat
        from datadog_api_client_dashboards.v1.model.widget_formula import WidgetFormula
        from datadog_api_client_dashboards.v1.model.log_query_definition import LogQueryDefinition
        from datadog_api_client_dashboards.v1.model.formula_and_function_query_definition import (
            FormulaAndFunctionQueryDefinition,
        )
        from datadog_api_client_dashboards.v1.model.list_stream_query import ListStreamQuery
        from datadog_api_client_dashboards.v1.model.formula_and_function_response_format import (
            FormulaAndFunctionResponseFormat,
        )
        from datadog_api_client_dashboards.v1.model.widget_sort_by import WidgetSortBy
        from datadog_api_client_dashboards.v1.model.geomap_widget_request_style import GeomapWidgetRequestStyle
        from datadog_api_client_dashboards.v1.model.table_widget_text_format_rule import TableWidgetTextFormatRule

        return {
            "columns": ([ListStreamColumn],),
            "conditional_formats": ([WidgetConditionalFormat],),
            "formulas": ([WidgetFormula],),
            "log_query": (LogQueryDefinition,),
            "q": (str,),
            "queries": ([FormulaAndFunctionQueryDefinition],),
            "query": (ListStreamQuery,),
            "response_format": (FormulaAndFunctionResponseFormat,),
            "rum_query": (LogQueryDefinition,),
            "security_query": (LogQueryDefinition,),
            "sort": (WidgetSortBy,),
            "style": (GeomapWidgetRequestStyle,),
            "text_formats": ([TableWidgetTextFormatRule],),
        }

    attribute_map = {
        "columns": "columns",
        "conditional_formats": "conditional_formats",
        "formulas": "formulas",
        "log_query": "log_query",
        "q": "q",
        "queries": "queries",
        "query": "query",
        "response_format": "response_format",
        "rum_query": "rum_query",
        "security_query": "security_query",
        "sort": "sort",
        "style": "style",
        "text_formats": "text_formats",
    }

    def __init__(
        self_,
        columns: Union[List[ListStreamColumn], UnsetType] = unset,
        conditional_formats: Union[List[WidgetConditionalFormat], UnsetType] = unset,
        formulas: Union[List[WidgetFormula], UnsetType] = unset,
        log_query: Union[LogQueryDefinition, UnsetType] = unset,
        q: Union[str, UnsetType] = unset,
        queries: Union[
            List[
                Union[
                    FormulaAndFunctionQueryDefinition,
                    FormulaAndFunctionMetricQueryDefinition,
                    FormulaAndFunctionEventQueryDefinition,
                    FormulaAndFunctionProcessQueryDefinition,
                    FormulaAndFunctionApmDependencyStatsQueryDefinition,
                    FormulaAndFunctionApmResourceStatsQueryDefinition,
                    FormulaAndFunctionApmMetricsQueryDefinition,
                    FormulaAndFunctionSLOQueryDefinition,
                    FormulaAndFunctionCloudCostQueryDefinition,
                    FormulaAndFunctionProductAnalyticsExtendedQueryDefinition,
                    FormulaAndFunctionUserJourneyQueryDefinition,
                    FormulaAndFunctionRetentionQueryDefinition,
                ]
            ],
            UnsetType,
        ] = unset,
        query: Union[ListStreamQuery, UnsetType] = unset,
        response_format: Union[FormulaAndFunctionResponseFormat, UnsetType] = unset,
        rum_query: Union[LogQueryDefinition, UnsetType] = unset,
        security_query: Union[LogQueryDefinition, UnsetType] = unset,
        sort: Union[WidgetSortBy, UnsetType] = unset,
        style: Union[GeomapWidgetRequestStyle, UnsetType] = unset,
        text_formats: Union[List[TableWidgetTextFormatRule], UnsetType] = unset,
        **kwargs,
    ):
        """
        An updated geomap widget.

        :param columns: Widget columns.
        :type columns: [ListStreamColumn], optional

        :param conditional_formats: Threshold (numeric) conditional formatting rules may be used by a regions layer.
        :type conditional_formats: [WidgetConditionalFormat], optional

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param log_query: The log query.
        :type log_query: LogQueryDefinition, optional

        :param q: The widget metrics query. Deprecated - Use ``queries`` and ``formulas`` instead. **Deprecated**.
        :type q: str, optional

        :param queries: List of queries that can be returned directly or used in formulas.
        :type queries: [FormulaAndFunctionQueryDefinition], optional

        :param query: Updated list stream widget.
        :type query: ListStreamQuery, optional

        :param response_format: Timeseries, scalar, or event list response. Event list response formats are supported by Geomap widgets.
        :type response_format: FormulaAndFunctionResponseFormat, optional

        :param rum_query: The log query.
        :type rum_query: LogQueryDefinition, optional

        :param security_query: The log query.
        :type security_query: LogQueryDefinition, optional

        :param sort: The controls for sorting the widget.
        :type sort: WidgetSortBy, optional

        :param style: The style to apply to the request for points layer.
        :type style: GeomapWidgetRequestStyle, optional

        :param text_formats: Text formatting rules may be used by a points layer.
        :type text_formats: [TableWidgetTextFormatRule], optional
        """
        if columns is not unset:
            kwargs["columns"] = columns
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        if formulas is not unset:
            kwargs["formulas"] = formulas
        if log_query is not unset:
            kwargs["log_query"] = log_query
        if q is not unset:
            kwargs["q"] = q
        if queries is not unset:
            kwargs["queries"] = queries
        if query is not unset:
            kwargs["query"] = query
        if response_format is not unset:
            kwargs["response_format"] = response_format
        if rum_query is not unset:
            kwargs["rum_query"] = rum_query
        if security_query is not unset:
            kwargs["security_query"] = security_query
        if sort is not unset:
            kwargs["sort"] = sort
        if style is not unset:
            kwargs["style"] = style
        if text_formats is not unset:
            kwargs["text_formats"] = text_formats
        super().__init__(kwargs)
