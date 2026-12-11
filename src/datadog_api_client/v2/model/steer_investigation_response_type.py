# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SteerInvestigationResponseType(ModelSimple):
    """
    The resource type for steer investigation responses.

    :param value: If omitted defaults to "steer_investigation". Must be one of ["steer_investigation"].
    :type value: str
    """

    allowed_values = {
        "steer_investigation",
    }
    STEER_INVESTIGATION: ClassVar["SteerInvestigationResponseType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SteerInvestigationResponseType.STEER_INVESTIGATION = SteerInvestigationResponseType("steer_investigation")
