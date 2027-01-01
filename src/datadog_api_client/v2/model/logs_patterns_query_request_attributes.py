# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.logs_query_filter import LogsQueryFilter
    from datadog_api_client.v2.model.logs_patterns_query_options import LogsPatternsQueryOptions


class LogsPatternsQueryRequestAttributes(ModelNormal):
    validations = {
        "group_by": {
            "max_items": 10,
        },
        "pattern_field": {
            "max_length": 255,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_query_filter import LogsQueryFilter
        from datadog_api_client.v2.model.logs_patterns_query_options import LogsPatternsQueryOptions

        return {
            "filter": (LogsQueryFilter,),
            "group_by": ([str],),
            "options": (LogsPatternsQueryOptions,),
            "pattern_field": (str,),
        }

    attribute_map = {
        "filter": "filter",
        "group_by": "group_by",
        "options": "options",
        "pattern_field": "pattern_field",
    }

    def __init__(
        self_,
        filter: Union[LogsQueryFilter, UnsetType] = unset,
        group_by: Union[List[str], UnsetType] = unset,
        options: Union[LogsPatternsQueryOptions, UnsetType] = unset,
        pattern_field: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Settings of the logs patterns query.

        :param filter: The search and filter query settings
        :type filter: LogsQueryFilter, optional

        :param group_by: Log attributes whose values split the patterns into separate groups.
            Defaults to ``["service", "status"]`` when omitted. With an empty array, the patterns
            are not grouped.
        :type group_by: [str], optional

        :param options: Options that control how the patterns are computed.
        :type options: LogsPatternsQueryOptions, optional

        :param pattern_field: Log attribute whose text is grouped into patterns.
        :type pattern_field: str, optional
        """
        if filter is not unset:
            kwargs["filter"] = filter
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if options is not unset:
            kwargs["options"] = options
        if pattern_field is not unset:
            kwargs["pattern_field"] = pattern_field
        super().__init__(kwargs)
