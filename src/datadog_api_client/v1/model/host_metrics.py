# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class HostMetrics(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "cpu": (float, none_type),
            "iowait": (float, none_type),
            "load": (float, none_type),
        }

    attribute_map = {
        "cpu": "cpu",
        "iowait": "iowait",
        "load": "load",
    }

    def __init__(
        self_,
        cpu: Union[float, none_type, UnsetType] = unset,
        iowait: Union[float, none_type, UnsetType] = unset,
        load: Union[float, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Host Metrics collected.

        :param cpu: The percent of CPU used (everything but idle).
        :type cpu: float, none_type, optional

        :param iowait: The percent of CPU spent waiting on the IO (not reported for all platforms).
        :type iowait: float, none_type, optional

        :param load: The system load over the last 15 minutes.
        :type load: float, none_type, optional
        """
        if cpu is not unset:
            kwargs["cpu"] = cpu
        if iowait is not unset:
            kwargs["iowait"] = iowait
        if load is not unset:
            kwargs["load"] = load
        super().__init__(kwargs)
