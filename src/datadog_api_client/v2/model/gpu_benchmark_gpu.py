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


class GpuBenchmarkGpu(ModelNormal):
    validations = {
        "count": {
            "inclusive_maximum": 4096,
            "inclusive_minimum": 1,
        },
        "hour_price_usd": {
            "inclusive_maximum": 1000,
            "inclusive_minimum": 0,
        },
        "type": {
            "max_length": 64,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "hour_price_usd": (float,),
            "type": (str,),
        }

    attribute_map = {
        "count": "count",
        "hour_price_usd": "hour_price_usd",
        "type": "type",
    }

    def __init__(
        self_,
        count: Union[int, UnsetType] = unset,
        hour_price_usd: Union[float, UnsetType] = unset,
        type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The GPUs behind the endpoint, as the benchmark declares them, for endpoints whose
        deployment configuration GPU Monitoring can't read, such as a hosted API. Sweep steps
        count GPUs from ``count`` when a run has no captured configuration, and runs are tagged
        ``gpu_type`` with ``type``. Not part of the run definition. On update, it replaces the
        declared GPUs as a whole, and ``{}`` clears them.

        :param count: Number of GPUs that serve the endpoint.
        :type count: int, optional

        :param hour_price_usd: Price of one GPU per hour, in US dollars.
        :type hour_price_usd: float, optional

        :param type: The GPU model.
        :type type: str, optional
        """
        if count is not unset:
            kwargs["count"] = count
        if hour_price_usd is not unset:
            kwargs["hour_price_usd"] = hour_price_usd
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
