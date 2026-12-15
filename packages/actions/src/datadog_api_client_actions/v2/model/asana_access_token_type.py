# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AsanaAccessTokenType(ModelSimple):
    """
    The definition of the `AsanaAccessToken` object.

    :param value: If omitted defaults to "AsanaAccessToken". Must be one of ["AsanaAccessToken"].
    :type value: str
    """

    allowed_values = {
        "AsanaAccessToken",
    }
    ASANAACCESSTOKEN: ClassVar["AsanaAccessTokenType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AsanaAccessTokenType.ASANAACCESSTOKEN = AsanaAccessTokenType("AsanaAccessToken")
