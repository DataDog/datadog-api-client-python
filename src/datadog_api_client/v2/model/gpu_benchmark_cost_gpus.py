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


class GpuBenchmarkCostGpus(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "count": (int,),
            "model": (str,),
            "role": (str,),
            "usd_per_gpu_hour": (float,),
        }

    attribute_map = {
        "count": "count",
        "model": "model",
        "role": "role",
        "usd_per_gpu_hour": "usd_per_gpu_hour",
    }

    def __init__(
        self_,
        count: int,
        usd_per_gpu_hour: float,
        model: Union[str, UnsetType] = unset,
        role: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        One role's GPUs and their price.

        :param count: Number of GPUs.
        :type count: int

        :param model: GPU model. Unset when nothing names it.
        :type model: str, optional

        :param role: Role of the workers. Unset for the GPUs the benchmark declares.
        :type role: str, optional

        :param usd_per_gpu_hour: Price of one GPU per hour, in US dollars.
        :type usd_per_gpu_hour: float
        """
        if model is not unset:
            kwargs["model"] = model
        if role is not unset:
            kwargs["role"] = role
        super().__init__(kwargs)

        self_.count = count
        self_.usd_per_gpu_hour = usd_per_gpu_hour
