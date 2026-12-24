# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentStatusCategory(ModelSimple):
    """
    The lifecycle category of the status. Incidents in a `live` status are ongoing; incidents in a `resolved` or `completed` status are no longer ongoing.

    :param value: Must be one of ["live", "resolved", "completed"].
    :type value: str
    """

    allowed_values = {
        "live",
        "resolved",
        "completed",
    }
    LIVE: ClassVar["IncidentStatusCategory"]
    RESOLVED: ClassVar["IncidentStatusCategory"]
    COMPLETED: ClassVar["IncidentStatusCategory"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentStatusCategory.LIVE = IncidentStatusCategory("live")
IncidentStatusCategory.RESOLVED = IncidentStatusCategory("resolved")
IncidentStatusCategory.COMPLETED = IncidentStatusCategory("completed")
