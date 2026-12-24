# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentStatusType(ModelSimple):
    """
    Incident status resource type.

    :param value: If omitted defaults to "incident_statuses". Must be one of ["incident_statuses"].
    :type value: str
    """

    allowed_values = {
        "incident_statuses",
    }
    INCIDENT_STATUSES: ClassVar["IncidentStatusType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentStatusType.INCIDENT_STATUSES = IncidentStatusType("incident_statuses")
