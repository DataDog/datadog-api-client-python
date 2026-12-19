# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ResumeInvestigationResponseType(ModelSimple):
    """
    The resource type for resume investigation responses.

    :param value: If omitted defaults to "resume_investigation". Must be one of ["resume_investigation"].
    :type value: str
    """

    allowed_values = {
        "resume_investigation",
    }
    RESUME_INVESTIGATION: ClassVar["ResumeInvestigationResponseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ResumeInvestigationResponseType.RESUME_INVESTIGATION = ResumeInvestigationResponseType("resume_investigation")
