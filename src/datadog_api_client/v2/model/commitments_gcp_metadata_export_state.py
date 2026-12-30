# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CommitmentsGcpMetadataExportState(ModelSimple):
    """
    State of the committed use discount metadata export of a GCP billing account.

    :param value: Must be one of ["missing", "opted_out", "pending", "ok", "error"].
    :type value: str
    """

    allowed_values = {
        "missing",
        "opted_out",
        "pending",
        "ok",
        "error",
    }
    MISSING: ClassVar["CommitmentsGcpMetadataExportState"]
    OPTED_OUT: ClassVar["CommitmentsGcpMetadataExportState"]
    PENDING: ClassVar["CommitmentsGcpMetadataExportState"]
    OK: ClassVar["CommitmentsGcpMetadataExportState"]
    ERROR: ClassVar["CommitmentsGcpMetadataExportState"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CommitmentsGcpMetadataExportState.MISSING = CommitmentsGcpMetadataExportState("missing")
CommitmentsGcpMetadataExportState.OPTED_OUT = CommitmentsGcpMetadataExportState("opted_out")
CommitmentsGcpMetadataExportState.PENDING = CommitmentsGcpMetadataExportState("pending")
CommitmentsGcpMetadataExportState.OK = CommitmentsGcpMetadataExportState("ok")
CommitmentsGcpMetadataExportState.ERROR = CommitmentsGcpMetadataExportState("error")
