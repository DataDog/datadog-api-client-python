# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GcpScanOptionsInputUpdateDataType(ModelSimple):
    """
    GCP scan options resource type.

    :param value: If omitted defaults to "gcp_scan_options". Must be one of ["gcp_scan_options"].
    :type value: str
    """

    allowed_values = {
        "gcp_scan_options",
    }
    GCP_SCAN_OPTIONS: ClassVar["GcpScanOptionsInputUpdateDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GcpScanOptionsInputUpdateDataType.GCP_SCAN_OPTIONS = GcpScanOptionsInputUpdateDataType("gcp_scan_options")
