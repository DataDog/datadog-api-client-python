# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsContentBlockType(ModelSimple):
    """
    Discriminator for a single `display_block` content block. Adding a
        variant requires coordinated changes in the frontend renderer.

    :param value: Must be one of ["markdown", "header", "text", "json", "image", "univiz", "llmobs_trace", "frontend"].
    :type value: str
    """

    allowed_values = {
        "markdown",
        "header",
        "text",
        "json",
        "image",
        "univiz",
        "llmobs_trace",
        "frontend",
    }
    MARKDOWN: ClassVar["LLMObsContentBlockType"]
    HEADER: ClassVar["LLMObsContentBlockType"]
    TEXT: ClassVar["LLMObsContentBlockType"]
    JSON: ClassVar["LLMObsContentBlockType"]
    IMAGE: ClassVar["LLMObsContentBlockType"]
    UNIVIZ: ClassVar["LLMObsContentBlockType"]
    LLMOBS_TRACE: ClassVar["LLMObsContentBlockType"]
    FRONTEND: ClassVar["LLMObsContentBlockType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsContentBlockType.MARKDOWN = LLMObsContentBlockType("markdown")
LLMObsContentBlockType.HEADER = LLMObsContentBlockType("header")
LLMObsContentBlockType.TEXT = LLMObsContentBlockType("text")
LLMObsContentBlockType.JSON = LLMObsContentBlockType("json")
LLMObsContentBlockType.IMAGE = LLMObsContentBlockType("image")
LLMObsContentBlockType.UNIVIZ = LLMObsContentBlockType("univiz")
LLMObsContentBlockType.LLMOBS_TRACE = LLMObsContentBlockType("llmobs_trace")
LLMObsContentBlockType.FRONTEND = LLMObsContentBlockType("frontend")
