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
    from datadog_api_client.v2.model.gpu_benchmark_scenario_context import GpuBenchmarkScenarioContext
    from datadog_api_client.v2.model.gpu_benchmark_scenario_name import GpuBenchmarkScenarioName


class GpuBenchmarkScenario(ModelNormal):
    validations = {
        "duration_seconds": {
            "inclusive_maximum": 3600,
            "inclusive_minimum": 900,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_scenario_context import GpuBenchmarkScenarioContext
        from datadog_api_client.v2.model.gpu_benchmark_scenario_name import GpuBenchmarkScenarioName

        return {
            "context": (GpuBenchmarkScenarioContext,),
            "duration_seconds": (int,),
            "name": (GpuBenchmarkScenarioName,),
        }

    attribute_map = {
        "context": "context",
        "duration_seconds": "duration_seconds",
        "name": "name",
    }

    def __init__(
        self_,
        name: GpuBenchmarkScenarioName,
        context: Union[GpuBenchmarkScenarioContext, UnsetType] = unset,
        duration_seconds: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        A named AIPerf scenario, which fixes everything but the load.

        :param context: Context length of the replayed traces. Use ``256k`` for endpoints with a context window of about 256k tokens.
        :type context: GpuBenchmarkScenarioContext, optional

        :param duration_seconds: Length of the profiling phase, in seconds.
        :type duration_seconds: int, optional

        :param name: A named AIPerf scenario. ``agentx`` replays the AgentX traces published by SemiAnalysis: coding agent sessions, with their timing.
        :type name: GpuBenchmarkScenarioName
        """
        if context is not unset:
            kwargs["context"] = context
        if duration_seconds is not unset:
            kwargs["duration_seconds"] = duration_seconds
        super().__init__(kwargs)

        self_.name = name
