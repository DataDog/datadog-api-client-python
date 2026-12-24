# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class LogsPatternsQueryOptions(ModelNormal):
    validations = {
        "sample_size": {
            "inclusive_maximum": 10000,
            "inclusive_minimum": 1,
        },
        "samples_per_pattern": {
            "inclusive_maximum": 100,
            "inclusive_minimum": 0,
        },
        "time_buckets": {
            "inclusive_maximum": 500,
            "inclusive_minimum": 1,
        },
        "timezone": {
            "max_length": 64,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "ignore_empty_values": (bool,),
            "sample_size": (int,),
            "samples_per_pattern": (int,),
            "scaled": (bool,),
            "time_buckets": (int,),
            "timezone": (str,),
        }

    attribute_map = {
        "ignore_empty_values": "ignore_empty_values",
        "sample_size": "sample_size",
        "samples_per_pattern": "samples_per_pattern",
        "scaled": "scaled",
        "time_buckets": "time_buckets",
        "timezone": "timezone",
    }

    def __init__(
        self_,
        ignore_empty_values: Union[bool, UnsetType] = unset,
        sample_size: Union[int, UnsetType] = unset,
        samples_per_pattern: Union[int, UnsetType] = unset,
        scaled: Union[bool, UnsetType] = unset,
        time_buckets: Union[int, UnsetType] = unset,
        timezone: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Options that control how the patterns are computed.

        :param ignore_empty_values: Whether logs with an empty or missing ``pattern_field`` are left out of the patterns.
        :type ignore_empty_values: bool, optional

        :param sample_size: Maximum number of matching logs sampled to compute the patterns. When more logs
            match the query, the patterns are computed on a sample of them.
        :type sample_size: int, optional

        :param samples_per_pattern: Maximum number of sample logs returned for each pattern.
        :type samples_per_pattern: int, optional

        :param scaled: Whether pattern counts are also extrapolated from the sample to all matching logs.
            When ``false`` , the counts cover only the sampled logs.
        :type scaled: bool, optional

        :param time_buckets: Number of time buckets in the volume timeseries of each pattern. The buckets split
            the time range of the query into intervals of equal length, returned in
            ``data.attributes.time_range``.
        :type time_buckets: int, optional

        :param timezone: Timezone used to resolve date math in ``filter.from`` and ``filter.to``. It can be
            GMT, UTC, an offset from UTC (such as UTC+1), or a Timezone Database identifier
            (such as America/New_York).
        :type timezone: str, optional
        """
        if ignore_empty_values is not unset:
            kwargs["ignore_empty_values"] = ignore_empty_values
        if sample_size is not unset:
            kwargs["sample_size"] = sample_size
        if samples_per_pattern is not unset:
            kwargs["samples_per_pattern"] = samples_per_pattern
        if scaled is not unset:
            kwargs["scaled"] = scaled
        if time_buckets is not unset:
            kwargs["time_buckets"] = time_buckets
        if timezone is not unset:
            kwargs["timezone"] = timezone
        super().__init__(kwargs)
