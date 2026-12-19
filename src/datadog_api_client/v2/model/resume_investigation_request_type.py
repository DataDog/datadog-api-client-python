# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ResumeInvestigationRequestType(ModelSimple):
    """
    The resource type for resume investigation requests.

    :param value: If omitted defaults to "resume_investigation_request". Must be one of ["resume_investigation_request"].
    :type value: str
    """

    allowed_values = {
        "resume_investigation_request",
    }
    RESUME_INVESTIGATION_REQUEST: ClassVar["ResumeInvestigationRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ResumeInvestigationRequestType.RESUME_INVESTIGATION_REQUEST = ResumeInvestigationRequestType(
    "resume_investigation_request"
)
