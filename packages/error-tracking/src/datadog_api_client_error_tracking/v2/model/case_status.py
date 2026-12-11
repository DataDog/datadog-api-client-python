# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CaseStatus(ModelSimple):
    """
    Deprecated way of representing the work item status, which only supports OPEN, IN_PROGRESS, and CLOSED statuses. Use `status_name` instead.

    :param value: Must be one of ["OPEN", "IN_PROGRESS", "CLOSED"].
    :type value: str
    """

    allowed_values = {
        "OPEN",
        "IN_PROGRESS",
        "CLOSED",
    }
    OPEN: ClassVar["CaseStatus"]
    IN_PROGRESS: ClassVar["CaseStatus"]
    CLOSED: ClassVar["CaseStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CaseStatus.OPEN = CaseStatus("OPEN")
CaseStatus.IN_PROGRESS = CaseStatus("IN_PROGRESS")
CaseStatus.CLOSED = CaseStatus("CLOSED")
