# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentUserDefinedRoleType(ModelSimple):
    """
    Incident user-defined role resource type.

    :param value: If omitted defaults to "incident_user_defined_roles". Must be one of ["incident_user_defined_roles"].
    :type value: str
    """

    allowed_values = {
        "incident_user_defined_roles",
    }
    INCIDENT_USER_DEFINED_ROLES: ClassVar["IncidentUserDefinedRoleType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentUserDefinedRoleType.INCIDENT_USER_DEFINED_ROLES = IncidentUserDefinedRoleType("incident_user_defined_roles")
