# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TextMatchDoesNotContainType(ModelSimple):
    """
    Type discriminator.

    :param value: If omitted defaults to "does_not_contain". Must be one of ["does_not_contain"].
    :type value: str
    """

    allowed_values = {
        "does_not_contain",
    }
    DOES_NOT_CONTAIN: ClassVar["TextMatchDoesNotContainType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TextMatchDoesNotContainType.DOES_NOT_CONTAIN = TextMatchDoesNotContainType("does_not_contain")
