"""
Create an APM metric monitor returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.monitors_api import MonitorsApi
from datadog_api_client.v1.model.monitor import Monitor
from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_data_source import (
    MonitorFormulaAndFunctionApmMetricDataSource,
)
from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_operation_mode import (
    MonitorFormulaAndFunctionApmMetricOperationMode,
)
from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_query_definition import (
    MonitorFormulaAndFunctionApmMetricQueryDefinition,
)
from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_span_kind import (
    MonitorFormulaAndFunctionApmMetricSpanKind,
)
from datadog_api_client.v1.model.monitor_formula_and_function_apm_metric_stat import (
    MonitorFormulaAndFunctionApmMetricStat,
)
from datadog_api_client.v1.model.monitor_options import MonitorOptions
from datadog_api_client.v1.model.monitor_thresholds import MonitorThresholds
from datadog_api_client.v1.model.monitor_type import MonitorType

body = Monitor(
    name="Example-Monitor",
    type=MonitorType.APM_METRIC_ALERT,
    query='formula("query1").rollup("avg").last("5m") > 0.5',
    message="APM metric alert triggered",
    tags=[
        "test:examplemonitor",
        "env:ci",
    ],
    options=MonitorOptions(
        thresholds=MonitorThresholds(
            critical=0.5,
        ),
        variables=[
            MonitorFormulaAndFunctionApmMetricQueryDefinition(
                name="query1",
                data_source=MonitorFormulaAndFunctionApmMetricDataSource.APM_METRICS,
                stat=MonitorFormulaAndFunctionApmMetricStat.LATENCY_P95,
                service="web-store",
                span_kind=MonitorFormulaAndFunctionApmMetricSpanKind.SERVER,
                operation_mode=MonitorFormulaAndFunctionApmMetricOperationMode.UNION,
                group_by=[
                    "operation_name",
                ],
                query_filter="env:prod",
            ),
        ],
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = MonitorsApi(api_client)
    response = api_instance.create_monitor(body=body)

    print(response)
