# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RumSdkConfigType(ModelSimple):
    """
    The type of the resource. The value should always be `rum_sdk_config`.

    :param value: If omitted defaults to "rum_sdk_config". Must be one of ["rum_sdk_config"].
    :type value: str
    """

    allowed_values = {
        "rum_sdk_config",
    }
    RUM_SDK_CONFIG: ClassVar["RumSdkConfigType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RumSdkConfigType.RUM_SDK_CONFIG = RumSdkConfigType("rum_sdk_config")
