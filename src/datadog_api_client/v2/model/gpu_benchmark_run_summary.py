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
    from datadog_api_client.v2.model.gpu_benchmark_latency_stats import GpuBenchmarkLatencyStats
    from datadog_api_client.v2.model.gpu_benchmark_session_summary import GpuBenchmarkSessionSummary


class GpuBenchmarkRunSummary(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_latency_stats import GpuBenchmarkLatencyStats
        from datadog_api_client.v2.model.gpu_benchmark_session_summary import GpuBenchmarkSessionSummary

        return {
            "good_request_fraction": (float,),
            "itl_ms": (GpuBenchmarkLatencyStats,),
            "output_token_throughput": (float,),
            "request_throughput": (float,),
            "sessions": (GpuBenchmarkSessionSummary,),
            "total_token_throughput": (float,),
            "ttft_ms": (GpuBenchmarkLatencyStats,),
        }

    attribute_map = {
        "good_request_fraction": "good_request_fraction",
        "itl_ms": "itl_ms",
        "output_token_throughput": "output_token_throughput",
        "request_throughput": "request_throughput",
        "sessions": "sessions",
        "total_token_throughput": "total_token_throughput",
        "ttft_ms": "ttft_ms",
    }

    def __init__(
        self_,
        itl_ms: GpuBenchmarkLatencyStats,
        output_token_throughput: float,
        request_throughput: float,
        total_token_throughput: float,
        ttft_ms: GpuBenchmarkLatencyStats,
        good_request_fraction: Union[float, UnsetType] = unset,
        sessions: Union[GpuBenchmarkSessionSummary, UnsetType] = unset,
        **kwargs,
    ):
        """
        Results of a run, once recorded: latencies in milliseconds, throughput per second.

        :param good_request_fraction: Share of requests within the targets, from 0 to 1. Only set when the run has targets.
        :type good_request_fraction: float, optional

        :param itl_ms: Percentiles of a latency, in milliseconds.
        :type itl_ms: GpuBenchmarkLatencyStats

        :param output_token_throughput: Output tokens per second, across all requests.
        :type output_token_throughput: float

        :param request_throughput: Requests completed per second.
        :type request_throughput: float

        :param sessions: The sessions replayed during the run's profiling phase, end to end. Only for runs that
            replay traces, with a scenario or a dataset. A session is a root session and the
            subagents it spawned, such as one agentic investigation. Only the completed sessions,
            those the end of a fixed-duration phase didn't cut, count in the durations and the
            rate.
        :type sessions: GpuBenchmarkSessionSummary, optional

        :param total_token_throughput: Input and output tokens per second, across all requests.
        :type total_token_throughput: float

        :param ttft_ms: Percentiles of a latency, in milliseconds.
        :type ttft_ms: GpuBenchmarkLatencyStats
        """
        if good_request_fraction is not unset:
            kwargs["good_request_fraction"] = good_request_fraction
        if sessions is not unset:
            kwargs["sessions"] = sessions
        super().__init__(kwargs)

        self_.itl_ms = itl_ms
        self_.output_token_throughput = output_token_throughput
        self_.request_throughput = request_throughput
        self_.total_token_throughput = total_token_throughput
        self_.ttft_ms = ttft_ms
