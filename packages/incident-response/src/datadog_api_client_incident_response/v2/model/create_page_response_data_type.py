# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CreatePageResponseDataType(ModelSimple):
    """
    The type of resource used when creating an On-Call Page.

    :param value: If omitted defaults to "pages". Must be one of ["pages"].
    :type value: str
    """

    allowed_values = {
        "pages",
    }
    PAGES: ClassVar["CreatePageResponseDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CreatePageResponseDataType.PAGES = CreatePageResponseDataType("pages")
