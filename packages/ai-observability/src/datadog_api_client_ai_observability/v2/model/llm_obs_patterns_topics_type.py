# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsPatternsTopicsType(ModelSimple):
    """
    Resource type of an Agent Observability patterns topics response.

    :param value: If omitted defaults to "get_topics_response". Must be one of ["get_topics_response"].
    :type value: str
    """

    allowed_values = {
        "get_topics_response",
    }
    GET_TOPICS_RESPONSE: ClassVar["LLMObsPatternsTopicsType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsPatternsTopicsType.GET_TOPICS_RESPONSE = LLMObsPatternsTopicsType("get_topics_response")
