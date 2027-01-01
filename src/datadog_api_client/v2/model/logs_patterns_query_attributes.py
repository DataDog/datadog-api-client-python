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
    from datadog_api_client.v2.model.logs_pattern import LogsPattern
    from datadog_api_client.v2.model.logs_patterns_query_sampling import LogsPatternsQuerySampling
    from datadog_api_client.v2.model.logs_patterns_query_status import LogsPatternsQueryStatus
    from datadog_api_client.v2.model.logs_patterns_query_time_range import LogsPatternsQueryTimeRange


class LogsPatternsQueryAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_pattern import LogsPattern
        from datadog_api_client.v2.model.logs_patterns_query_sampling import LogsPatternsQuerySampling
        from datadog_api_client.v2.model.logs_patterns_query_status import LogsPatternsQueryStatus
        from datadog_api_client.v2.model.logs_patterns_query_time_range import LogsPatternsQueryTimeRange

        return {
            "log_count": (int,),
            "pattern_count": (int,),
            "patterns": ([LogsPattern],),
            "sampling": (LogsPatternsQuerySampling,),
            "status": (LogsPatternsQueryStatus,),
            "time_range": (LogsPatternsQueryTimeRange,),
        }

    attribute_map = {
        "log_count": "log_count",
        "pattern_count": "pattern_count",
        "patterns": "patterns",
        "sampling": "sampling",
        "status": "status",
        "time_range": "time_range",
    }

    def __init__(
        self_,
        status: LogsPatternsQueryStatus,
        time_range: LogsPatternsQueryTimeRange,
        log_count: Union[int, UnsetType] = unset,
        pattern_count: Union[int, UnsetType] = unset,
        patterns: Union[List[LogsPattern], UnsetType] = unset,
        sampling: Union[LogsPatternsQuerySampling, UnsetType] = unset,
        **kwargs,
    ):
        """
        Status and results of a logs patterns query.

        :param log_count: Number of logs matching the query.
        :type log_count: int, optional

        :param pattern_count: Number of patterns found, including the ones not returned in ``patterns``.
        :type pattern_count: int, optional

        :param patterns: Patterns, from the most to the least frequent.
        :type patterns: [LogsPattern], optional

        :param sampling: How the sample used to compute the patterns relates to all matching logs. Only returned
            when ``options.scaled`` is ``true``.
        :type sampling: LogsPatternsQuerySampling, optional

        :param status: Execution status of the query. While it is ``running`` , poll the query to get more
            complete results.
        :type status: LogsPatternsQueryStatus

        :param time_range: Time range of the query, with relative bounds such as ``now-15m`` resolved when the query
            started. The time buckets split it into equal intervals: with ``n`` buckets, bucket ``i``
            (from ``0`` ) starts at ``from + i * (to - from) / n``.
        :type time_range: LogsPatternsQueryTimeRange
        """
        if log_count is not unset:
            kwargs["log_count"] = log_count
        if pattern_count is not unset:
            kwargs["pattern_count"] = pattern_count
        if patterns is not unset:
            kwargs["patterns"] = patterns
        if sampling is not unset:
            kwargs["sampling"] = sampling
        super().__init__(kwargs)

        self_.status = status
        self_.time_range = time_range
