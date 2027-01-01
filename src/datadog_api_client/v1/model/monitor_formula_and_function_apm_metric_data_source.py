# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorFormulaAndFunctionApmMetricDataSource(ModelSimple):
    """
    Data source for APM metric queries.

    :param value: If omitted defaults to "apm_metrics". Must be one of ["apm_metrics"].
    :type value: str
    """

    allowed_values = {
        "apm_metrics",
    }
    APM_METRICS: ClassVar["MonitorFormulaAndFunctionApmMetricDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorFormulaAndFunctionApmMetricDataSource.APM_METRICS = MonitorFormulaAndFunctionApmMetricDataSource("apm_metrics")
