# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkScenarioName(ModelSimple):
    """
    A named AIPerf scenario. `agentx` replays the AgentX traces published by SemiAnalysis: coding agent sessions, with their timing.

    :param value: If omitted defaults to "agentx". Must be one of ["agentx"].
    :type value: str
    """

    allowed_values = {
        "agentx",
    }
    AGENTX: ClassVar["GpuBenchmarkScenarioName"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkScenarioName.AGENTX = GpuBenchmarkScenarioName("agentx")
