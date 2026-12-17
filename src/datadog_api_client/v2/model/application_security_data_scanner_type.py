# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApplicationSecurityDataScannerType(ModelSimple):
    """
    The type of the resource. The value should always be `application_security_data_scanner`.

    :param value: If omitted defaults to "application_security_data_scanner". Must be one of ["application_security_data_scanner"].
    :type value: str
    """

    allowed_values = {
        "application_security_data_scanner",
    }
    APPLICATION_SECURITY_DATA_SCANNER: ClassVar["ApplicationSecurityDataScannerType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApplicationSecurityDataScannerType.APPLICATION_SECURITY_DATA_SCANNER = ApplicationSecurityDataScannerType(
    "application_security_data_scanner"
)
