# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsContentBlockHeaderLevel(ModelSimple):
    """
    Visual size for a `header` block.

    :param value: Must be one of ["sm", "md", "lg", "xl"].
    :type value: str
    """

    allowed_values = {
        "sm",
        "md",
        "lg",
        "xl",
    }
    SM: ClassVar["LLMObsContentBlockHeaderLevel"]
    MD: ClassVar["LLMObsContentBlockHeaderLevel"]
    LG: ClassVar["LLMObsContentBlockHeaderLevel"]
    XL: ClassVar["LLMObsContentBlockHeaderLevel"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsContentBlockHeaderLevel.SM = LLMObsContentBlockHeaderLevel("sm")
LLMObsContentBlockHeaderLevel.MD = LLMObsContentBlockHeaderLevel("md")
LLMObsContentBlockHeaderLevel.LG = LLMObsContentBlockHeaderLevel("lg")
LLMObsContentBlockHeaderLevel.XL = LLMObsContentBlockHeaderLevel("xl")
