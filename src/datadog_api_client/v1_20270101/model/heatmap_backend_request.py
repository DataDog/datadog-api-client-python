# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class HeatmapBackendRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Heatmap Backend Request.

        :param q: Widget query. Deprecated - Use `queries` and `formulas` instead.
        :type q: str

        :param style: Request Style.
        :type style: RequestStyle, optional

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Timeseries response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatTimeseries

        :param process_query: Process Query Definition.
        :type process_query: ProcessQueryDefinition

        :param number_format: Widget Number Format.
        :type number_format: WidgetNumberFormat, optional

        :param query: Metrics query configuration for histogram requests.
        :type query: MetricsHistogramQuery

        :param request_type: Histogram request type discriminator.
        :type request_type: HistogramRequestType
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
        from datadog_api_client.v1_20270101.model.styled_metric_request import StyledMetricRequest
        from datadog_api_client.v1_20270101.model.heatmap_backend_request_formula import HeatmapBackendRequestFormula
        from datadog_api_client.v1_20270101.model.styled_process_request import StyledProcessRequest
        from datadog_api_client.v1_20270101.model.styled_metrics_histogram_request import StyledMetricsHistogramRequest

        return {
            "oneOf": [
                StyledMetricRequest,
                HeatmapBackendRequestFormula,
                StyledProcessRequest,
                StyledMetricsHistogramRequest,
            ],
        }
