# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RemediationGroupStatus(ModelSimple):
    """
    Status of the remediation group: `triage` when the group has no case, or `open`, `in_progress`, or `closed`,
        following the status of its case.

    :param value: Must be one of ["triage", "open", "in_progress", "closed"].
    :type value: str
    """

    allowed_values = {
        "triage",
        "open",
        "in_progress",
        "closed",
    }
    TRIAGE: ClassVar["RemediationGroupStatus"]
    OPEN: ClassVar["RemediationGroupStatus"]
    IN_PROGRESS: ClassVar["RemediationGroupStatus"]
    CLOSED: ClassVar["RemediationGroupStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RemediationGroupStatus.TRIAGE = RemediationGroupStatus("triage")
RemediationGroupStatus.OPEN = RemediationGroupStatus("open")
RemediationGroupStatus.IN_PROGRESS = RemediationGroupStatus("in_progress")
RemediationGroupStatus.CLOSED = RemediationGroupStatus("closed")
