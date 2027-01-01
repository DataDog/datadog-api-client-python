# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class DistributionBackendRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Distribution Backend Request.

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Scalar response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatScalar

        :param sort: Scalar Formula Sort.
        :type sort: ScalarFormulaSort, optional

        :param style: Request Style.
        :type style: RequestStyle, optional

        :param q: Widget query. Deprecated - Use `queries` and `formulas` instead.
        :type q: str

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
        from datadog_api_client.v1_20270101.model.distribution_backend_request_formula import (
            DistributionBackendRequestFormula,
        )
        from datadog_api_client.v1_20270101.model.styled_metric_request import StyledMetricRequest
        from datadog_api_client.v1_20270101.model.distribution_backend_request_log_query import (
            DistributionBackendRequestLogQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_apm_query import (
            DistributionBackendRequestApmQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_network_query import (
            DistributionBackendRequestNetworkQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_rum_query import (
            DistributionBackendRequestRumQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_security_query import (
            DistributionBackendRequestSecurityQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_event_query import (
            DistributionBackendRequestEventQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_profile_metrics_query import (
            DistributionBackendRequestProfileMetricsQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_audit_query import (
            DistributionBackendRequestAuditQuery,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_apm_stats_query import (
            DistributionBackendRequestApmStatsQuery,
        )
        from datadog_api_client.v1_20270101.model.styled_process_request import StyledProcessRequest
        from datadog_api_client.v1_20270101.model.styled_metrics_histogram_request import StyledMetricsHistogramRequest
        from datadog_api_client.v1_20270101.model.distribution_backend_request_histogram import (
            DistributionBackendRequestHistogram,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_histogram2 import (
            DistributionBackendRequestHistogram2,
        )
        from datadog_api_client.v1_20270101.model.distribution_backend_request_histogram3 import (
            DistributionBackendRequestHistogram3,
        )

        return {
            "oneOf": [
                DistributionBackendRequestFormula,
                StyledMetricRequest,
                DistributionBackendRequestLogQuery,
                DistributionBackendRequestApmQuery,
                DistributionBackendRequestNetworkQuery,
                DistributionBackendRequestRumQuery,
                DistributionBackendRequestSecurityQuery,
                DistributionBackendRequestEventQuery,
                DistributionBackendRequestProfileMetricsQuery,
                DistributionBackendRequestAuditQuery,
                DistributionBackendRequestApmStatsQuery,
                StyledProcessRequest,
                StyledMetricsHistogramRequest,
                DistributionBackendRequestHistogram,
                DistributionBackendRequestHistogram2,
                DistributionBackendRequestHistogram3,
            ],
        }
