# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricServerFilteringEntryType(ModelSimple):
    """
    Server filtering entry type.

    :param value: Must be one of ["metric_server_filtering_metric_names", "metric_server_filtering_prefixes", "metric_server_filtering_except_prefixes", "metric_server_filtering_except_metric_names"].
    :type value: str
    """

    allowed_values = {
        "metric_server_filtering_metric_names",
        "metric_server_filtering_prefixes",
        "metric_server_filtering_except_prefixes",
        "metric_server_filtering_except_metric_names",
    }
    METRIC_SERVER_FILTERING_METRIC_NAMES: ClassVar["MetricServerFilteringEntryType"]
    METRIC_SERVER_FILTERING_PREFIXES: ClassVar["MetricServerFilteringEntryType"]
    METRIC_SERVER_FILTERING_EXCEPT_PREFIXES: ClassVar["MetricServerFilteringEntryType"]
    METRIC_SERVER_FILTERING_EXCEPT_METRIC_NAMES: ClassVar["MetricServerFilteringEntryType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricServerFilteringEntryType.METRIC_SERVER_FILTERING_METRIC_NAMES = MetricServerFilteringEntryType(
    "metric_server_filtering_metric_names"
)
MetricServerFilteringEntryType.METRIC_SERVER_FILTERING_PREFIXES = MetricServerFilteringEntryType(
    "metric_server_filtering_prefixes"
)
MetricServerFilteringEntryType.METRIC_SERVER_FILTERING_EXCEPT_PREFIXES = MetricServerFilteringEntryType(
    "metric_server_filtering_except_prefixes"
)
MetricServerFilteringEntryType.METRIC_SERVER_FILTERING_EXCEPT_METRIC_NAMES = MetricServerFilteringEntryType(
    "metric_server_filtering_except_metric_names"
)
