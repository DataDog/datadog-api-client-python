# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ConnectedTeamRefDataType(ModelSimple):
    """
    External team resource type.

    :param value: If omitted defaults to "github_team". Must be one of ["github_team", "servicenow_team"].
    :type value: str
    """

    allowed_values = {
        "github_team",
        "servicenow_team",
    }
    GITHUB_TEAM: ClassVar["ConnectedTeamRefDataType"]
    SERVICENOW_TEAM: ClassVar["ConnectedTeamRefDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ConnectedTeamRefDataType.GITHUB_TEAM = ConnectedTeamRefDataType("github_team")
ConnectedTeamRefDataType.SERVICENOW_TEAM = ConnectedTeamRefDataType("servicenow_team")
