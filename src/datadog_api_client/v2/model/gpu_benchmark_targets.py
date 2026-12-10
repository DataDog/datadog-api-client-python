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


class GpuBenchmarkTargets(ModelNormal):
    validations = {
        "itl_ms": {
            "inclusive_minimum": 0,
        },
        "ttft_ms": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "itl_ms": (float,),
            "ttft_ms": (float,),
        }

    attribute_map = {
        "itl_ms": "itl_ms",
        "ttft_ms": "ttft_ms",
    }

    def __init__(self_, itl_ms: Union[float, UnsetType] = unset, ttft_ms: Union[float, UnsetType] = unset, **kwargs):
        """
        Latency targets. A request within all of them counts as a good request. Zero or omitted means no target.

        :param itl_ms: Target inter-token latency (time per output token), in milliseconds.
        :type itl_ms: float, optional

        :param ttft_ms: Target time to first token, in milliseconds.
        :type ttft_ms: float, optional
        """
        if itl_ms is not unset:
            kwargs["itl_ms"] = itl_ms
        if ttft_ms is not unset:
            kwargs["ttft_ms"] = ttft_ms
        super().__init__(kwargs)
