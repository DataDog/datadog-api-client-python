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


class GpuBenchmarkLatencyStats(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "p50": (float,),
            "p90": (float,),
            "p99": (float,),
        }

    attribute_map = {
        "p50": "p50",
        "p90": "p90",
        "p99": "p99",
    }

    def __init__(
        self_,
        p50: Union[float, UnsetType] = unset,
        p90: Union[float, UnsetType] = unset,
        p99: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Percentiles of a latency, in milliseconds.

        :param p50: Median.
        :type p50: float, optional

        :param p90: 90th percentile.
        :type p90: float, optional

        :param p99: 99th percentile.
        :type p99: float, optional
        """
        if p50 is not unset:
            kwargs["p50"] = p50
        if p90 is not unset:
            kwargs["p90"] = p90
        if p99 is not unset:
            kwargs["p99"] = p99
        super().__init__(kwargs)
