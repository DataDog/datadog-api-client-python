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
    from datadog_api_client.v2.model.gpu_benchmark_config_capture import GpuBenchmarkConfigCapture


class GpuBenchmarkDeploymentConfig(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_config_capture import GpuBenchmarkConfigCapture

        return {
            "end": (GpuBenchmarkConfigCapture,),
            "start": (GpuBenchmarkConfigCapture,),
        }

    attribute_map = {
        "end": "end",
        "start": "start",
    }

    def __init__(
        self_,
        end: Union[GpuBenchmarkConfigCapture, UnsetType] = unset,
        start: Union[GpuBenchmarkConfigCapture, UnsetType] = unset,
        **kwargs,
    ):
        """
        How the run's deployment was configured, read from your Datadog data when the run started and when it ended. A phase is omitted until it is captured. Only returned when getting a single run.

        :param end: The deployment's configuration at one phase of the run.
        :type end: GpuBenchmarkConfigCapture, optional

        :param start: The deployment's configuration at one phase of the run.
        :type start: GpuBenchmarkConfigCapture, optional
        """
        if end is not unset:
            kwargs["end"] = end
        if start is not unset:
            kwargs["start"] = start
        super().__init__(kwargs)
