# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class TimeseriesWidgetRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Timeseries Widget Request.

        :param display_type: Widget Display Type.
        :type display_type: WidgetDisplayType, optional

        :param metadata: Backend Request Metadata.
        :type metadata: [TimeseriesWidgetExpressionAlias], optional

        :param on_right_yaxis: On right yaxis.
        :type on_right_yaxis: bool, optional

        :param q: Widget query. Deprecated - Use `queries` and `formulas` instead.
        :type q: str

        :param style: Timeseries Request Style.
        :type style: TimeseriesRequestStyle, optional

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Timeseries response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatTimeseries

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

        :param process_query: Process Query Definition.
        :type process_query: ProcessQueryDefinition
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
        from datadog_api_client.v1_20270101.model.timeseries_widget_metric_request import TimeseriesWidgetMetricRequest
        from datadog_api_client.v1_20270101.model.timeseries_widget_formula_request import (
            TimeseriesWidgetFormulaRequest,
        )
        from datadog_api_client.v1_20270101.model.timeseries_widget_log_request import TimeseriesWidgetLogRequest
        from datadog_api_client.v1_20270101.model.timeseries_widget_apm_request import TimeseriesWidgetApmRequest
        from datadog_api_client.v1_20270101.model.timeseries_widget_network_request import (
            TimeseriesWidgetNetworkRequest,
        )
        from datadog_api_client.v1_20270101.model.timeseries_widget_rum_request import TimeseriesWidgetRumRequest
        from datadog_api_client.v1_20270101.model.timeseries_widget_security_request import (
            TimeseriesWidgetSecurityRequest,
        )
        from datadog_api_client.v1_20270101.model.timeseries_widget_event_request import TimeseriesWidgetEventRequest
        from datadog_api_client.v1_20270101.model.timeseries_widget_profiling_metrics_request import (
            TimeseriesWidgetProfilingMetricsRequest,
        )
        from datadog_api_client.v1_20270101.model.timeseries_widget_audit_request import TimeseriesWidgetAuditRequest
        from datadog_api_client.v1_20270101.model.timeseries_widget_process_request import (
            TimeseriesWidgetProcessRequest,
        )

        return {
            "oneOf": [
                TimeseriesWidgetMetricRequest,
                TimeseriesWidgetFormulaRequest,
                TimeseriesWidgetLogRequest,
                TimeseriesWidgetApmRequest,
                TimeseriesWidgetNetworkRequest,
                TimeseriesWidgetRumRequest,
                TimeseriesWidgetSecurityRequest,
                TimeseriesWidgetEventRequest,
                TimeseriesWidgetProfilingMetricsRequest,
                TimeseriesWidgetAuditRequest,
                TimeseriesWidgetProcessRequest,
            ],
        }
