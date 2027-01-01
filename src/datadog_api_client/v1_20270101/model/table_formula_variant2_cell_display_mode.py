# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TableFormulaVariant2CellDisplayMode(ModelSimple):
    """
    Table Formula Variant2 Cell Display Mode.

    :param value: If omitted defaults to "trend". Must be one of ["trend"].
    :type value: str
    """

    allowed_values = {
        "trend",
    }
    TREND: ClassVar["TableFormulaVariant2CellDisplayMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TableFormulaVariant2CellDisplayMode.TREND = TableFormulaVariant2CellDisplayMode("trend")
