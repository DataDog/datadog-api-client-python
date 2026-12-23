# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorFormulaAndFunctionApmMetricSpanKind(ModelSimple):
    """
    Span kind to query. Required when `operation_mode` is `union`. Must not be set when `operation_mode` is `primary`.

    :param value: Must be one of ["server", "client", "producer", "consumer", "internal"].
    :type value: str
    """

    allowed_values = {
        "server",
        "client",
        "producer",
        "consumer",
        "internal",
    }
    SERVER: ClassVar["MonitorFormulaAndFunctionApmMetricSpanKind"]
    CLIENT: ClassVar["MonitorFormulaAndFunctionApmMetricSpanKind"]
    PRODUCER: ClassVar["MonitorFormulaAndFunctionApmMetricSpanKind"]
    CONSUMER: ClassVar["MonitorFormulaAndFunctionApmMetricSpanKind"]
    INTERNAL: ClassVar["MonitorFormulaAndFunctionApmMetricSpanKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorFormulaAndFunctionApmMetricSpanKind.SERVER = MonitorFormulaAndFunctionApmMetricSpanKind("server")
MonitorFormulaAndFunctionApmMetricSpanKind.CLIENT = MonitorFormulaAndFunctionApmMetricSpanKind("client")
MonitorFormulaAndFunctionApmMetricSpanKind.PRODUCER = MonitorFormulaAndFunctionApmMetricSpanKind("producer")
MonitorFormulaAndFunctionApmMetricSpanKind.CONSUMER = MonitorFormulaAndFunctionApmMetricSpanKind("consumer")
MonitorFormulaAndFunctionApmMetricSpanKind.INTERNAL = MonitorFormulaAndFunctionApmMetricSpanKind("internal")
