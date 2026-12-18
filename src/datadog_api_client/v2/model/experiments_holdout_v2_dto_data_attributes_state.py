# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsHoldoutV2DTODataAttributesState(ModelSimple):
    """
    Lifecycle phase of the holdout.

    :param value: Must be one of ["PENDING", "INCLUDING", "WAITING_FOR_ANALYSIS", "ANALYSING", "COMPLETE", "ARCHIVED", "UNKNOWN"].
    :type value: str
    """

    allowed_values = {
        "PENDING",
        "INCLUDING",
        "WAITING_FOR_ANALYSIS",
        "ANALYSING",
        "COMPLETE",
        "ARCHIVED",
        "UNKNOWN",
    }
    PENDING: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]
    INCLUDING: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]
    WAITING_FOR_ANALYSIS: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]
    ANALYSING: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]
    COMPLETE: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]
    ARCHIVED: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]
    UNKNOWN: ClassVar["ExperimentsHoldoutV2DTODataAttributesState"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsHoldoutV2DTODataAttributesState.PENDING = ExperimentsHoldoutV2DTODataAttributesState("PENDING")
ExperimentsHoldoutV2DTODataAttributesState.INCLUDING = ExperimentsHoldoutV2DTODataAttributesState("INCLUDING")
ExperimentsHoldoutV2DTODataAttributesState.WAITING_FOR_ANALYSIS = ExperimentsHoldoutV2DTODataAttributesState(
    "WAITING_FOR_ANALYSIS"
)
ExperimentsHoldoutV2DTODataAttributesState.ANALYSING = ExperimentsHoldoutV2DTODataAttributesState("ANALYSING")
ExperimentsHoldoutV2DTODataAttributesState.COMPLETE = ExperimentsHoldoutV2DTODataAttributesState("COMPLETE")
ExperimentsHoldoutV2DTODataAttributesState.ARCHIVED = ExperimentsHoldoutV2DTODataAttributesState("ARCHIVED")
ExperimentsHoldoutV2DTODataAttributesState.UNKNOWN = ExperimentsHoldoutV2DTODataAttributesState("UNKNOWN")
