# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FormulaAndFunctionMetricSemanticMode(ModelSimple):
    """
    Semantic mode for metrics queries.
        - `native`: Only include data matching the metric name specified in the query.
        - `combined`: Include data for the named metric as well as equivalent metrics from other naming schemes (such as OpenTelemetry).

    :param value: Must be one of ["native", "combined"].
    :type value: str
    """

    allowed_values = {
        "native",
        "combined",
    }
    NATIVE: ClassVar["FormulaAndFunctionMetricSemanticMode"]
    COMBINED: ClassVar["FormulaAndFunctionMetricSemanticMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FormulaAndFunctionMetricSemanticMode.NATIVE = FormulaAndFunctionMetricSemanticMode("native")
FormulaAndFunctionMetricSemanticMode.COMBINED = FormulaAndFunctionMetricSemanticMode("combined")
