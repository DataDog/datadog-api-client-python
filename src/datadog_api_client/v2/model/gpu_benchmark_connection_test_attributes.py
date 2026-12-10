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
    from datadog_api_client.v2.model.gpu_benchmark_endpoint import GpuBenchmarkEndpoint


class GpuBenchmarkConnectionTestAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_endpoint import GpuBenchmarkEndpoint

        return {
            "endpoint": (GpuBenchmarkEndpoint,),
            "error": (str,),
            "http_status": (int,),
            "latency_ms": (float,),
            "model_listed": (bool,),
            "ok": (bool,),
            "output_tokens": (int,),
            "streamed": (bool,),
            "ttft_ms": (float,),
        }

    attribute_map = {
        "endpoint": "endpoint",
        "error": "error",
        "http_status": "http_status",
        "latency_ms": "latency_ms",
        "model_listed": "model_listed",
        "ok": "ok",
        "output_tokens": "output_tokens",
        "streamed": "streamed",
        "ttft_ms": "ttft_ms",
    }

    def __init__(
        self_,
        endpoint: GpuBenchmarkEndpoint,
        latency_ms: float,
        ok: bool,
        output_tokens: int,
        streamed: bool,
        ttft_ms: float,
        error: Union[str, UnsetType] = unset,
        http_status: Union[int, UnsetType] = unset,
        model_listed: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        What one test request to the endpoint got back.

        :param endpoint: The OpenAI-compatible chat completions endpoint under test.
        :type endpoint: GpuBenchmarkEndpoint

        :param error: Why the request failed.
        :type error: str, optional

        :param http_status: Status code of the chat completion response. Omitted when there was none.
        :type http_status: int, optional

        :param latency_ms: Time to the whole response, in milliseconds.
        :type latency_ms: float

        :param model_listed: Whether ``GET /v1/models`` lists the model. Omitted when the endpoint doesn't serve it.
        :type model_listed: bool, optional

        :param ok: Whether the endpoint answered with a success status and at least one token.
        :type ok: bool

        :param output_tokens: Number of output tokens received.
        :type output_tokens: int

        :param streamed: Whether the content arrived in more than one chunk.
        :type streamed: bool

        :param ttft_ms: Time to the first content token, or to the whole response when not streaming, in milliseconds.
        :type ttft_ms: float
        """
        if error is not unset:
            kwargs["error"] = error
        if http_status is not unset:
            kwargs["http_status"] = http_status
        if model_listed is not unset:
            kwargs["model_listed"] = model_listed
        super().__init__(kwargs)

        self_.endpoint = endpoint
        self_.latency_ms = latency_ms
        self_.ok = ok
        self_.output_tokens = output_tokens
        self_.streamed = streamed
        self_.ttft_ms = ttft_ms
