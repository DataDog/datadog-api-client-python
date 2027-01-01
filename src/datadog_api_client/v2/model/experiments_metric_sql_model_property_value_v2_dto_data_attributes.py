# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ExperimentsMetricSQLModelPropertyValueV2DTODataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "pipeline_column_suffix": (str,),
            "value": (str,),
        }

    attribute_map = {
        "count": "count",
        "pipeline_column_suffix": "pipeline_column_suffix",
        "value": "value",
    }
    read_only_vars = {
        "pipeline_column_suffix",
    }

    def __init__(self_, count: int, pipeline_column_suffix: str, value: str, **kwargs):
        """
        Fields of a metric SQL model property value.

        :param count: Number of times the value appeared in the last value discovery.
        :type count: int

        :param pipeline_column_suffix: Read-only. The value part of the breakout column name
            ``aggregation_<AGGREGATION_SUFFIX>_<PROPERTY_SUFFIX>_<VALUE_SUFFIX>``.
        :type pipeline_column_suffix: str

        :param value: The property value.
        :type value: str
        """
        super().__init__(kwargs)

        self_.count = count
        self_.pipeline_column_suffix = pipeline_column_suffix
        self_.value = value
