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
    from datadog_api_client.v2.model.gpu_benchmark_extra_body import GpuBenchmarkExtraBody
    from datadog_api_client.v2.model.gpu_benchmark_header_name import GpuBenchmarkHeaderName


class GpuBenchmarkEndpoint(ModelNormal):
    validations = {
        "server_metrics_urls": {
            "max_items": 4,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_extra_body import GpuBenchmarkExtraBody
        from datadog_api_client.v2.model.gpu_benchmark_header_name import GpuBenchmarkHeaderName

        return {
            "extra_body": (GpuBenchmarkExtraBody,),
            "headers": ([GpuBenchmarkHeaderName],),
            "model": (str,),
            "server_metrics_urls": ([str],),
            "streaming": (bool,),
            "url": (str,),
        }

    attribute_map = {
        "extra_body": "extra_body",
        "headers": "headers",
        "model": "model",
        "server_metrics_urls": "server_metrics_urls",
        "streaming": "streaming",
        "url": "url",
    }

    def __init__(
        self_,
        model: str,
        streaming: bool,
        url: str,
        extra_body: Union[GpuBenchmarkExtraBody, UnsetType] = unset,
        headers: Union[List[GpuBenchmarkHeaderName], UnsetType] = unset,
        server_metrics_urls: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        The OpenAI-compatible chat completions endpoint under test.

        :param extra_body: Fields merged into the body of every request, such as sampling parameters. At most 32
            fields and 4096 bytes encoded. Fields that runs set themselves are rejected: ``model`` ,
            ``messages`` , ``prompt`` , ``stream`` , ``stream_options`` , ``n`` , ``max_tokens`` ,
            ``max_completion_tokens`` , ``min_tokens`` (see ``workload.force_min_tokens`` ) and
            ``ignore_eos``. Part of the run definition. Stored and returned as is, so not for
            secrets: use headers. On update, it replaces the stored extra body as a whole, and ``{}``
            removes it.
        :type extra_body: GpuBenchmarkExtraBody, optional

        :param headers: Custom headers sent with every request, by name.
        :type headers: [GpuBenchmarkHeaderName], optional

        :param model: Model name sent in requests.
        :type model: str

        :param server_metrics_urls: Prometheus endpoints scraped during runs in addition to the endpoint's own, such as an
            engine worker's ``/metrics`` behind a frontend. Each follows the same host rules as
            ``endpoint.url`` for the benchmark's location, and appears once. Not part of the run
            definition. On update, they replace the stored URLs as a whole, and ``[]`` removes them.
        :type server_metrics_urls: [str], optional

        :param streaming: Whether requests stream their responses.
        :type streaming: bool

        :param url: Base URL of the endpoint.
        :type url: str
        """
        if extra_body is not unset:
            kwargs["extra_body"] = extra_body
        if headers is not unset:
            kwargs["headers"] = headers
        if server_metrics_urls is not unset:
            kwargs["server_metrics_urls"] = server_metrics_urls
        super().__init__(kwargs)

        self_.model = model
        self_.streaming = streaming
        self_.url = url
