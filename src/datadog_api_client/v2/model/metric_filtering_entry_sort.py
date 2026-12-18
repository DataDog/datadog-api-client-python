# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricFilteringEntrySort(ModelSimple):
    """
    Sort order of a filtering entry list. Prefix with `-` for descending order.

    :param value: Must be one of ["value", "-value", "updated_timestamp", "-updated_timestamp"].
    :type value: str
    """

    allowed_values = {
        "value",
        "-value",
        "updated_timestamp",
        "-updated_timestamp",
    }
    VALUE_ASCENDING: ClassVar["MetricFilteringEntrySort"]
    VALUE_DESCENDING: ClassVar["MetricFilteringEntrySort"]
    UPDATED_TIMESTAMP_ASCENDING: ClassVar["MetricFilteringEntrySort"]
    UPDATED_TIMESTAMP_DESCENDING: ClassVar["MetricFilteringEntrySort"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricFilteringEntrySort.VALUE_ASCENDING = MetricFilteringEntrySort("value")
MetricFilteringEntrySort.VALUE_DESCENDING = MetricFilteringEntrySort("-value")
MetricFilteringEntrySort.UPDATED_TIMESTAMP_ASCENDING = MetricFilteringEntrySort("updated_timestamp")
MetricFilteringEntrySort.UPDATED_TIMESTAMP_DESCENDING = MetricFilteringEntrySort("-updated_timestamp")
