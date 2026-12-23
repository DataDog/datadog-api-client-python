# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorFormulaAndFunctionApmMetricStat(ModelSimple):
    """
    Statistic to compute for an APM metric query.

    :param value: Must be one of ["error_rate", "errors_per_second", "hits_per_second", "apdex", "latency_avg", "latency_p50", "latency_p75", "latency_p90", "latency_p95", "latency_p99", "errors", "hits", "latency_max", "latency_p999", "latency_distribution", "total_time", "satisfied", "tolerating", "apdex_total"].
    :type value: str
    """

    allowed_values = {
        "error_rate",
        "errors_per_second",
        "hits_per_second",
        "apdex",
        "latency_avg",
        "latency_p50",
        "latency_p75",
        "latency_p90",
        "latency_p95",
        "latency_p99",
        "errors",
        "hits",
        "latency_max",
        "latency_p999",
        "latency_distribution",
        "total_time",
        "satisfied",
        "tolerating",
        "apdex_total",
    }
    ERROR_RATE: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    ERRORS_PER_SECOND: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    HITS_PER_SECOND: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    APDEX: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_AVG: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_P50: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_P75: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_P90: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_P95: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_P99: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    ERRORS: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    HITS: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_MAX: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_P999: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    LATENCY_DISTRIBUTION: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    TOTAL_TIME: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    SATISFIED: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    TOLERATING: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]
    APDEX_TOTAL: ClassVar["MonitorFormulaAndFunctionApmMetricStat"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorFormulaAndFunctionApmMetricStat.ERROR_RATE = MonitorFormulaAndFunctionApmMetricStat("error_rate")
MonitorFormulaAndFunctionApmMetricStat.ERRORS_PER_SECOND = MonitorFormulaAndFunctionApmMetricStat("errors_per_second")
MonitorFormulaAndFunctionApmMetricStat.HITS_PER_SECOND = MonitorFormulaAndFunctionApmMetricStat("hits_per_second")
MonitorFormulaAndFunctionApmMetricStat.APDEX = MonitorFormulaAndFunctionApmMetricStat("apdex")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_AVG = MonitorFormulaAndFunctionApmMetricStat("latency_avg")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_P50 = MonitorFormulaAndFunctionApmMetricStat("latency_p50")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_P75 = MonitorFormulaAndFunctionApmMetricStat("latency_p75")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_P90 = MonitorFormulaAndFunctionApmMetricStat("latency_p90")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_P95 = MonitorFormulaAndFunctionApmMetricStat("latency_p95")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_P99 = MonitorFormulaAndFunctionApmMetricStat("latency_p99")
MonitorFormulaAndFunctionApmMetricStat.ERRORS = MonitorFormulaAndFunctionApmMetricStat("errors")
MonitorFormulaAndFunctionApmMetricStat.HITS = MonitorFormulaAndFunctionApmMetricStat("hits")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_MAX = MonitorFormulaAndFunctionApmMetricStat("latency_max")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_P999 = MonitorFormulaAndFunctionApmMetricStat("latency_p999")
MonitorFormulaAndFunctionApmMetricStat.LATENCY_DISTRIBUTION = MonitorFormulaAndFunctionApmMetricStat(
    "latency_distribution"
)
MonitorFormulaAndFunctionApmMetricStat.TOTAL_TIME = MonitorFormulaAndFunctionApmMetricStat("total_time")
MonitorFormulaAndFunctionApmMetricStat.SATISFIED = MonitorFormulaAndFunctionApmMetricStat("satisfied")
MonitorFormulaAndFunctionApmMetricStat.TOLERATING = MonitorFormulaAndFunctionApmMetricStat("tolerating")
MonitorFormulaAndFunctionApmMetricStat.APDEX_TOTAL = MonitorFormulaAndFunctionApmMetricStat("apdex_total")
