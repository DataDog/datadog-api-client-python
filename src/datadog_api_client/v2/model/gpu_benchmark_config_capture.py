# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_inference_engine import GpuBenchmarkInferenceEngine
    from datadog_api_client.v2.model.gpu_benchmark_config_group import GpuBenchmarkConfigGroup
    from datadog_api_client.v2.model.gpu_benchmark_config_capture_status import GpuBenchmarkConfigCaptureStatus


class GpuBenchmarkConfigCapture(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_inference_engine import GpuBenchmarkInferenceEngine
        from datadog_api_client.v2.model.gpu_benchmark_config_group import GpuBenchmarkConfigGroup
        from datadog_api_client.v2.model.gpu_benchmark_config_capture_status import GpuBenchmarkConfigCaptureStatus

        return {
            "captured_at": (datetime,),
            "engine": (GpuBenchmarkInferenceEngine,),
            "engine_version": (str,),
            "groups": ([GpuBenchmarkConfigGroup],),
            "model": (str,),
            "status": (GpuBenchmarkConfigCaptureStatus,),
        }

    attribute_map = {
        "captured_at": "captured_at",
        "engine": "engine",
        "engine_version": "engine_version",
        "groups": "groups",
        "model": "model",
        "status": "status",
    }

    def __init__(
        self_,
        captured_at: datetime,
        engine: GpuBenchmarkInferenceEngine,
        groups: List[GpuBenchmarkConfigGroup],
        status: GpuBenchmarkConfigCaptureStatus,
        engine_version: Union[str, UnsetType] = unset,
        model: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The deployment's configuration at one phase of the run.

        :param captured_at: When the configuration was read.
        :type captured_at: datetime

        :param engine: Inference engine of the deployment.
        :type engine: GpuBenchmarkInferenceEngine

        :param engine_version: Version of the engine.
        :type engine_version: str, optional

        :param groups: Groups of workers, by role.
        :type groups: [GpuBenchmarkConfigGroup]

        :param model: Model served.
        :type model: str, optional

        :param status: Whether every source of the configuration was read: ``complete`` , ``partial`` (a source could not be read) or ``failed`` (none could).
        :type status: GpuBenchmarkConfigCaptureStatus
        """
        if engine_version is not unset:
            kwargs["engine_version"] = engine_version
        if model is not unset:
            kwargs["model"] = model
        super().__init__(kwargs)

        self_.captured_at = captured_at
        self_.engine = engine
        self_.groups = groups
        self_.status = status
