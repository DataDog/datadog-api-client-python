# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ScaRequestDataType(ModelSimple):
    """
    The type identifier for SCA dependency analysis requests.

    :param value: If omitted defaults to "scarequests". Must be one of ["scarequests"].
    :type value: str
    """

    allowed_values = {
        "scarequests",
    }
    SCAREQUESTS: ClassVar["ScaRequestDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ScaRequestDataType.SCAREQUESTS = ScaRequestDataType("scarequests")
