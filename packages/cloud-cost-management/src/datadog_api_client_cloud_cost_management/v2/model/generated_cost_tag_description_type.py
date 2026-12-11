# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GeneratedCostTagDescriptionType(ModelSimple):
    """
    Type of the AI-generated Cloud Cost Management tag description resource.

    :param value: If omitted defaults to "cost_generated_tag_description". Must be one of ["cost_generated_tag_description"].
    :type value: str
    """

    allowed_values = {
        "cost_generated_tag_description",
    }
    COST_GENERATED_TAG_DESCRIPTION: ClassVar["GeneratedCostTagDescriptionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GeneratedCostTagDescriptionType.COST_GENERATED_TAG_DESCRIPTION = GeneratedCostTagDescriptionType(
    "cost_generated_tag_description"
)
