# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentPostmortemStatus(ModelSimple):
    """
    The review status of the postmortem.

    :param value: Must be one of ["draft", "in_review", "completed"].
    :type value: str
    """

    allowed_values = {
        "draft",
        "in_review",
        "completed",
    }
    DRAFT: ClassVar["IncidentPostmortemStatus"]
    IN_REVIEW: ClassVar["IncidentPostmortemStatus"]
    COMPLETED: ClassVar["IncidentPostmortemStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentPostmortemStatus.DRAFT = IncidentPostmortemStatus("draft")
IncidentPostmortemStatus.IN_REVIEW = IncidentPostmortemStatus("in_review")
IncidentPostmortemStatus.COMPLETED = IncidentPostmortemStatus("completed")
