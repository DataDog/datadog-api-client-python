# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LLMObsCustomPricingServiceTier(ModelSimple):
    """
    The provider service tier the rule applies to. Only `standard` is supported.

    :param value: If omitted defaults to "standard". Must be one of ["standard"].
    :type value: str
    """

    allowed_values = {
        "standard",
    }
    STANDARD: ClassVar["LLMObsCustomPricingServiceTier"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LLMObsCustomPricingServiceTier.STANDARD = LLMObsCustomPricingServiceTier("standard")
