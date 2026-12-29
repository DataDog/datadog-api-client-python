# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentTransitionFormElementType(ModelSimple):
    """
    The kind of input the form element asks for. `user_defined_field` asks for the value of an incident field; `responder_role` asks for a responder to fill a role.

    :param value: Must be one of ["user_defined_field", "responder_role"].
    :type value: str
    """

    allowed_values = {
        "user_defined_field",
        "responder_role",
    }
    USER_DEFINED_FIELD: ClassVar["IncidentTransitionFormElementType"]
    RESPONDER_ROLE: ClassVar["IncidentTransitionFormElementType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentTransitionFormElementType.USER_DEFINED_FIELD = IncidentTransitionFormElementType("user_defined_field")
IncidentTransitionFormElementType.RESPONDER_ROLE = IncidentTransitionFormElementType("responder_role")
