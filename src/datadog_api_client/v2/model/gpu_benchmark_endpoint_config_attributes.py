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
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_group import GpuBenchmarkEndpointConfigGroup
    from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_source import GpuBenchmarkEndpointConfigSource


class GpuBenchmarkEndpointConfigAttributes(ModelNormal):
    validations = {
        "engine_version": {
            "max_length": 200,
        },
        "groups": {
            "max_items": 4,
            "min_items": 1,
        },
        "model": {
            "max_length": 200,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_inference_engine import GpuBenchmarkInferenceEngine
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_group import GpuBenchmarkEndpointConfigGroup
        from datadog_api_client.v2.model.gpu_benchmark_endpoint_config_source import GpuBenchmarkEndpointConfigSource

        return {
            "captured_at": (datetime,),
            "engine": (GpuBenchmarkInferenceEngine,),
            "engine_version": (str,),
            "groups": ([GpuBenchmarkEndpointConfigGroup],),
            "model": (str,),
            "source": (GpuBenchmarkEndpointConfigSource,),
        }

    attribute_map = {
        "captured_at": "captured_at",
        "engine": "engine",
        "engine_version": "engine_version",
        "groups": "groups",
        "model": "model",
        "source": "source",
    }

    def __init__(
        self_,
        groups: List[GpuBenchmarkEndpointConfigGroup],
        source: GpuBenchmarkEndpointConfigSource,
        captured_at: Union[datetime, UnsetType] = unset,
        engine: Union[GpuBenchmarkInferenceEngine, UnsetType] = unset,
        engine_version: Union[str, UnsetType] = unset,
        model: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        How a hosted endpoint was configured during the run.

        :param captured_at: When the configuration was read. Defaults to when it is declared.
        :type captured_at: datetime, optional

        :param engine: Inference engine of the deployment.
        :type engine: GpuBenchmarkInferenceEngine, optional

        :param engine_version: Version of the engine.
        :type engine_version: str, optional

        :param groups: Groups of workers, by role, each role at most once.
        :type groups: [GpuBenchmarkEndpointConfigGroup]

        :param model: Model served.
        :type model: str, optional

        :param source: Where the declared configuration came from: written by hand ( ``declared`` ), or read from the Baseten API ( ``baseten_api`` ).
        :type source: GpuBenchmarkEndpointConfigSource
        """
        if captured_at is not unset:
            kwargs["captured_at"] = captured_at
        if engine is not unset:
            kwargs["engine"] = engine
        if engine_version is not unset:
            kwargs["engine_version"] = engine_version
        if model is not unset:
            kwargs["model"] = model
        super().__init__(kwargs)

        self_.groups = groups
        self_.source = source
