# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IncidentTransitionFormType(ModelSimple):
    """
    Incident transition form resource type.

    :param value: If omitted defaults to "transition_forms". Must be one of ["transition_forms"].
    :type value: str
    """

    allowed_values = {
        "transition_forms",
    }
    TRANSITION_FORMS: ClassVar["IncidentTransitionFormType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IncidentTransitionFormType.TRANSITION_FORMS = IncidentTransitionFormType("transition_forms")
