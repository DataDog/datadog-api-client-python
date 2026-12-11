# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SyntheticsFastTestType(ModelSimple):
    """
    Type of the Synthetic fast test that produced this result.

    :param value: Must be one of ["fast-api", "fast-browser", "api", "network"].
    :type value: str
    """

    allowed_values = {
        "fast-api",
        "fast-browser",
        "api",
        "network",
    }
    FAST_API: ClassVar["SyntheticsFastTestType"]
    FAST_BROWSER: ClassVar["SyntheticsFastTestType"]
    API: ClassVar["SyntheticsFastTestType"]
    NETWORK: ClassVar["SyntheticsFastTestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SyntheticsFastTestType.FAST_API = SyntheticsFastTestType("fast-api")
SyntheticsFastTestType.FAST_BROWSER = SyntheticsFastTestType("fast-browser")
SyntheticsFastTestType.API = SyntheticsFastTestType("api")
SyntheticsFastTestType.NETWORK = SyntheticsFastTestType("network")
