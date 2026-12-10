# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_session_duration_stats import GpuBenchmarkSessionDurationStats


class GpuBenchmarkSessionSummary(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_session_duration_stats import GpuBenchmarkSessionDurationStats

        return {
            "completed": (int,),
            "e2e_s": (GpuBenchmarkSessionDurationStats,),
            "per_hour": (float,),
            "started": (int,),
        }

    attribute_map = {
        "completed": "completed",
        "e2e_s": "e2e_s",
        "per_hour": "per_hour",
        "started": "started",
    }

    def __init__(
        self_,
        completed: int,
        e2e_s: GpuBenchmarkSessionDurationStats,
        started: int,
        per_hour: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        The sessions replayed during the run's profiling phase, end to end. Only for runs that
        replay traces, with a scenario or a dataset. A session is a root session and the
        subagents it spawned, such as one agentic investigation. Only the completed sessions,
        those the end of a fixed-duration phase didn't cut, count in the durations and the
        rate.

        :param completed: Number of sessions completed.
        :type completed: int

        :param e2e_s: Percentiles and mean of the end-to-end duration of the completed sessions, in seconds.
        :type e2e_s: GpuBenchmarkSessionDurationStats

        :param per_hour: Sessions completed per hour.
        :type per_hour: float, optional

        :param started: Number of sessions started.
        :type started: int
        """
        if per_hour is not unset:
            kwargs["per_hour"] = per_hour
        super().__init__(kwargs)

        self_.completed = completed
        self_.e2e_s = e2e_s
        self_.started = started
