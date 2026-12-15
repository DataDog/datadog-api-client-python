# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ProductAnalyticsFormulaRetentionRequestType(ModelSimple):
    """
    The resource type identifier for a retention scalar or retention timeseries request.

    :param value: If omitted defaults to "formula_retention_request". Must be one of ["formula_retention_request"].
    :type value: str
    """

    allowed_values = {
        "formula_retention_request",
    }
    FORMULA_RETENTION_REQUEST: ClassVar["ProductAnalyticsFormulaRetentionRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ProductAnalyticsFormulaRetentionRequestType.FORMULA_RETENTION_REQUEST = ProductAnalyticsFormulaRetentionRequestType(
    "formula_retention_request"
)
