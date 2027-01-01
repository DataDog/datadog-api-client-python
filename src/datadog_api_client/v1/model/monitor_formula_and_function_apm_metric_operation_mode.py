# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorFormulaAndFunctionApmMetricOperationMode(ModelSimple):
    """
    Operation mode used for aggregate operation values.

    :param value: Must be one of ["union", "primary"].
    :type value: str
    """

    allowed_values = {
        "union",
        "primary",
    }
    UNION: ClassVar["MonitorFormulaAndFunctionApmMetricOperationMode"]
    PRIMARY: ClassVar["MonitorFormulaAndFunctionApmMetricOperationMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorFormulaAndFunctionApmMetricOperationMode.UNION = MonitorFormulaAndFunctionApmMetricOperationMode("union")
MonitorFormulaAndFunctionApmMetricOperationMode.PRIMARY = MonitorFormulaAndFunctionApmMetricOperationMode("primary")
