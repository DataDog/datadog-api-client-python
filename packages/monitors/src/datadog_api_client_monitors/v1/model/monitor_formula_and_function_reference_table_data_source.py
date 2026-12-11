# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MonitorFormulaAndFunctionReferenceTableDataSource(ModelSimple):
    """
    Data source for reference table queries.

    :param value: If omitted defaults to "reference_table". Must be one of ["reference_table"].
    :type value: str
    """

    allowed_values = {
        "reference_table",
    }
    REFERENCE_TABLE: ClassVar["MonitorFormulaAndFunctionReferenceTableDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MonitorFormulaAndFunctionReferenceTableDataSource.REFERENCE_TABLE = MonitorFormulaAndFunctionReferenceTableDataSource(
    "reference_table"
)
