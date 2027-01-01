# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FormulaAndFunctionMetricDataSource(ModelSimple):
    """
    Formula And Function Metric Data Source.

    :param value: Must be one of ["metrics", "cloud_cost", "datadog_usage"].
    :type value: str
    """

    allowed_values = {
        "metrics",
        "cloud_cost",
        "datadog_usage",
    }
    METRICS: ClassVar["FormulaAndFunctionMetricDataSource"]
    CLOUD_COST: ClassVar["FormulaAndFunctionMetricDataSource"]
    DATADOG_USAGE: ClassVar["FormulaAndFunctionMetricDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FormulaAndFunctionMetricDataSource.METRICS = FormulaAndFunctionMetricDataSource("metrics")
FormulaAndFunctionMetricDataSource.CLOUD_COST = FormulaAndFunctionMetricDataSource("cloud_cost")
FormulaAndFunctionMetricDataSource.DATADOG_USAGE = FormulaAndFunctionMetricDataSource("datadog_usage")
