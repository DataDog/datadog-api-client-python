# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AssetType(ModelSimple):
    """
    The asset type. `ServerlessFunction` is deprecated and no longer returned or accepted by the API; use `ServerlessFunctionCode` instead.

    :param value: Must be one of ["Repository", "Service", "Host", "HostImage", "Image", "ServerlessFunction", "ServerlessFunctionCode"].
    :type value: str
    """

    allowed_values = {
        "Repository",
        "Service",
        "Host",
        "HostImage",
        "Image",
        "ServerlessFunction",
        "ServerlessFunctionCode",
    }
    REPOSITORY: ClassVar["AssetType"]
    SERVICE: ClassVar["AssetType"]
    HOST: ClassVar["AssetType"]
    HOSTIMAGE: ClassVar["AssetType"]
    IMAGE: ClassVar["AssetType"]
    SERVERLESSFUNCTION: ClassVar["AssetType"]
    SERVERLESSFUNCTIONCODE: ClassVar["AssetType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AssetType.REPOSITORY = AssetType("Repository")
AssetType.SERVICE = AssetType("Service")
AssetType.HOST = AssetType("Host")
AssetType.HOSTIMAGE = AssetType("HostImage")
AssetType.IMAGE = AssetType("Image")
AssetType.SERVERLESSFUNCTION = AssetType("ServerlessFunction")
AssetType.SERVERLESSFUNCTIONCODE = AssetType("ServerlessFunctionCode")
