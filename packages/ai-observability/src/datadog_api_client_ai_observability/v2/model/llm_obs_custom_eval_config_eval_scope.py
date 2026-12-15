# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsCustomEvalConfigEvalScope(ModelSimple):
    """
    Scope at which to evaluate spans. `trace_fan_out` requires `llm_judge_config.target_query`.

    :param value: Must be one of ["span", "trace", "trace_fan_out", "session"].
    :type value: str
    """

    allowed_values = {
        "span",
        "trace",
        "trace_fan_out",
        "session",
    }
    SPAN: ClassVar["LLMObsCustomEvalConfigEvalScope"]
    TRACE: ClassVar["LLMObsCustomEvalConfigEvalScope"]
    TRACE_FAN_OUT: ClassVar["LLMObsCustomEvalConfigEvalScope"]
    SESSION: ClassVar["LLMObsCustomEvalConfigEvalScope"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsCustomEvalConfigEvalScope.SPAN = LLMObsCustomEvalConfigEvalScope("span")
LLMObsCustomEvalConfigEvalScope.TRACE = LLMObsCustomEvalConfigEvalScope("trace")
LLMObsCustomEvalConfigEvalScope.TRACE_FAN_OUT = LLMObsCustomEvalConfigEvalScope("trace_fan_out")
LLMObsCustomEvalConfigEvalScope.SESSION = LLMObsCustomEvalConfigEvalScope("session")
