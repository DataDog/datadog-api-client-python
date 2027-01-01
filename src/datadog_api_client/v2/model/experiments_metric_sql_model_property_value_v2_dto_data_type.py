# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsMetricSQLModelPropertyValueV2DTODataType(ModelSimple):
    """
    Metric SQL model property values resource type.

    :param value: If omitted defaults to "metric-sql-model-property-values". Must be one of ["metric-sql-model-property-values"].
    :type value: str
    """

    allowed_values = {
        "metric-sql-model-property-values",
    }
    METRIC_SQL_MODEL_PROPERTY_VALUES: ClassVar["ExperimentsMetricSQLModelPropertyValueV2DTODataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsMetricSQLModelPropertyValueV2DTODataType.METRIC_SQL_MODEL_PROPERTY_VALUES = (
    ExperimentsMetricSQLModelPropertyValueV2DTODataType("metric-sql-model-property-values")
)
