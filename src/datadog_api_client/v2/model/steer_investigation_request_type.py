# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SteerInvestigationRequestType(ModelSimple):
    """
    The resource type for steer investigation requests.

    :param value: If omitted defaults to "steer_investigation_request". Must be one of ["steer_investigation_request"].
    :type value: str
    """

    allowed_values = {
        "steer_investigation_request",
    }
    STEER_INVESTIGATION_REQUEST: ClassVar["SteerInvestigationRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SteerInvestigationRequestType.STEER_INVESTIGATION_REQUEST = SteerInvestigationRequestType("steer_investigation_request")
