# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.logs_pattern_count_estimate import LogsPatternCountEstimate
    from datadog_api_client.v2.model.logs_pattern_sample import LogsPatternSample
    from datadog_api_client.v2.model.logs_pattern_top_index import LogsPatternTopIndex


class LogsPattern(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.logs_pattern_count_estimate import LogsPatternCountEstimate
        from datadog_api_client.v2.model.logs_pattern_sample import LogsPatternSample
        from datadog_api_client.v2.model.logs_pattern_top_index import LogsPatternTopIndex

        return {
            "estimated_count": (LogsPatternCountEstimate,),
            "estimated_count_by_time_bucket": ([LogsPatternCountEstimate],),
            "first_seen": (datetime,),
            "group": ({str: (str,)},),
            "last_seen": (datetime,),
            "pattern": (str,),
            "percent_of_logs": (float,),
            "query": (str,),
            "rank": (int,),
            "sampled_count": (int,),
            "sampled_count_by_time_bucket": ([int],),
            "samples": ([LogsPatternSample],),
            "top_index": (LogsPatternTopIndex,),
        }

    attribute_map = {
        "estimated_count": "estimated_count",
        "estimated_count_by_time_bucket": "estimated_count_by_time_bucket",
        "first_seen": "first_seen",
        "group": "group",
        "last_seen": "last_seen",
        "pattern": "pattern",
        "percent_of_logs": "percent_of_logs",
        "query": "query",
        "rank": "rank",
        "sampled_count": "sampled_count",
        "sampled_count_by_time_bucket": "sampled_count_by_time_bucket",
        "samples": "samples",
        "top_index": "top_index",
    }

    def __init__(
        self_,
        first_seen: datetime,
        group: Dict[str, str],
        last_seen: datetime,
        pattern: str,
        query: str,
        rank: int,
        sampled_count: int,
        sampled_count_by_time_bucket: List[int],
        samples: List[LogsPatternSample],
        estimated_count: Union[LogsPatternCountEstimate, UnsetType] = unset,
        estimated_count_by_time_bucket: Union[List[LogsPatternCountEstimate], UnsetType] = unset,
        percent_of_logs: Union[float, UnsetType] = unset,
        top_index: Union[LogsPatternTopIndex, UnsetType] = unset,
        **kwargs,
    ):
        """
        A pattern and the logs that match it.

        :param estimated_count: Number of logs extrapolated from the sample to all matching logs.
        :type estimated_count: LogsPatternCountEstimate, optional

        :param estimated_count_by_time_bucket: Estimated number of matching logs that belong to the pattern, for each time bucket.
            Only returned when ``options.scaled`` is ``true``.
        :type estimated_count_by_time_bucket: [LogsPatternCountEstimate], optional

        :param first_seen: Timestamp of the oldest sampled log that matches the pattern.
        :type first_seen: datetime

        :param group: Values of the ``group_by`` attributes shared by the logs of the pattern. Empty when
            ``group_by`` is an empty array.
        :type group: {str: (str,)}

        :param last_seen: Timestamp of the most recent sampled log that matches the pattern.
        :type last_seen: datetime

        :param pattern: Text of the logs, with its variable parts replaced by wildcards ( ``*`` ).
        :type pattern: str

        :param percent_of_logs: Share of the matching logs that belong to the pattern, between 0 and 100.
            Only returned when ``options.scaled`` is ``true``.
        :type percent_of_logs: float, optional

        :param query: Search query that matches the logs of the pattern.
        :type query: str

        :param rank: Position of the pattern, starting at 1 for the most frequent one.
        :type rank: int

        :param sampled_count: Number of sampled logs that match the pattern.
        :type sampled_count: int

        :param sampled_count_by_time_bucket: Number of sampled logs that match the pattern, for each time bucket, from the oldest to
            the most recent. See ``data.attributes.time_range`` for the bucket bounds.
        :type sampled_count_by_time_bucket: [int]

        :param samples: Sample logs that match the pattern.
        :type samples: [LogsPatternSample]

        :param top_index: Index that holds the most sampled logs of the pattern.
        :type top_index: LogsPatternTopIndex, optional
        """
        if estimated_count is not unset:
            kwargs["estimated_count"] = estimated_count
        if estimated_count_by_time_bucket is not unset:
            kwargs["estimated_count_by_time_bucket"] = estimated_count_by_time_bucket
        if percent_of_logs is not unset:
            kwargs["percent_of_logs"] = percent_of_logs
        if top_index is not unset:
            kwargs["top_index"] = top_index
        super().__init__(kwargs)

        self_.first_seen = first_seen
        self_.group = group
        self_.last_seen = last_seen
        self_.pattern = pattern
        self_.query = query
        self_.rank = rank
        self_.sampled_count = sampled_count
        self_.sampled_count_by_time_bucket = sampled_count_by_time_bucket
        self_.samples = samples
