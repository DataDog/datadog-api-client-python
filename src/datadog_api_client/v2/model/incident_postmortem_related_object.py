# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentPostmortemRelatedObject(ModelSimple):
    """
    A related resource that can be included with an incident postmortem.

    :param value: Must be one of ["incident", "last_modified_by_user", "postmortem_owner_user", "postmortem_owner_responder"].
    :type value: str
    """

    allowed_values = {
        "incident",
        "last_modified_by_user",
        "postmortem_owner_user",
        "postmortem_owner_responder",
    }
    INCIDENT: ClassVar["IncidentPostmortemRelatedObject"]
    LAST_MODIFIED_BY_USER: ClassVar["IncidentPostmortemRelatedObject"]
    POSTMORTEM_OWNER_USER: ClassVar["IncidentPostmortemRelatedObject"]
    POSTMORTEM_OWNER_RESPONDER: ClassVar["IncidentPostmortemRelatedObject"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentPostmortemRelatedObject.INCIDENT = IncidentPostmortemRelatedObject("incident")
IncidentPostmortemRelatedObject.LAST_MODIFIED_BY_USER = IncidentPostmortemRelatedObject("last_modified_by_user")
IncidentPostmortemRelatedObject.POSTMORTEM_OWNER_USER = IncidentPostmortemRelatedObject("postmortem_owner_user")
IncidentPostmortemRelatedObject.POSTMORTEM_OWNER_RESPONDER = IncidentPostmortemRelatedObject(
    "postmortem_owner_responder"
)
