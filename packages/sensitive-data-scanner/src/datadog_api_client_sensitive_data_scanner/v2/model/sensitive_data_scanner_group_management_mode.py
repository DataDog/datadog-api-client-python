# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SensitiveDataScannerGroupManagementMode(ModelSimple):
    """
    How the rules of the scanning group are managed. A `managed` group includes every library rule
        with one of its subscribed rule labels. A `user` group only includes the rules added to it.

    :param value: Must be one of ["managed", "user"].
    :type value: str
    """

    allowed_values = {
        "managed",
        "user",
    }
    MANAGED: ClassVar["SensitiveDataScannerGroupManagementMode"]
    USER: ClassVar["SensitiveDataScannerGroupManagementMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SensitiveDataScannerGroupManagementMode.MANAGED = SensitiveDataScannerGroupManagementMode("managed")
SensitiveDataScannerGroupManagementMode.USER = SensitiveDataScannerGroupManagementMode("user")
