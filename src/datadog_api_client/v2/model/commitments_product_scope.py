# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CommitmentsProductScope(ModelSimple):
    """
    Whether an Azure request covers a single product or all products.

    :param value: If omitted defaults to "single". Must be one of ["single", "all"].
    :type value: str
    """

    allowed_values = {
        "single",
        "all",
    }
    SINGLE: ClassVar["CommitmentsProductScope"]
    ALL: ClassVar["CommitmentsProductScope"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CommitmentsProductScope.SINGLE = CommitmentsProductScope("single")
CommitmentsProductScope.ALL = CommitmentsProductScope("all")
