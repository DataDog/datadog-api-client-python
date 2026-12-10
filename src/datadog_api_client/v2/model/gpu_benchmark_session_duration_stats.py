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


class GpuBenchmarkSessionDurationStats(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "mean": (float,),
            "p50": (float,),
            "p90": (float,),
            "p99": (float,),
        }

    attribute_map = {
        "mean": "mean",
        "p50": "p50",
        "p90": "p90",
        "p99": "p99",
    }

    def __init__(
        self_,
        mean: Union[float, UnsetType] = unset,
        p50: Union[float, UnsetType] = unset,
        p90: Union[float, UnsetType] = unset,
        p99: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Percentiles and mean of the end-to-end duration of the completed sessions, in seconds.

        :param mean: Mean.
        :type mean: float, optional

        :param p50: Median.
        :type p50: float, optional

        :param p90: 90th percentile.
        :type p90: float, optional

        :param p99: 99th percentile.
        :type p99: float, optional
        """
        if mean is not unset:
            kwargs["mean"] = mean
        if p50 is not unset:
            kwargs["p50"] = p50
        if p90 is not unset:
            kwargs["p90"] = p90
        if p99 is not unset:
            kwargs["p99"] = p99
        super().__init__(kwargs)
