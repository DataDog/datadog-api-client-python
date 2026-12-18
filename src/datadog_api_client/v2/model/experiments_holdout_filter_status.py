# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsHoldoutFilterStatus(ModelSimple):
    """
    Active holdout lifecycle status filter value.

    :param value: Must be one of ["PENDING", "INCLUDING", "WAITING_FOR_ANALYSIS", "ANALYSING", "COMPLETE"].
    :type value: str
    """

    allowed_values = {
        "PENDING",
        "INCLUDING",
        "WAITING_FOR_ANALYSIS",
        "ANALYSING",
        "COMPLETE",
    }
    PENDING: ClassVar["ExperimentsHoldoutFilterStatus"]
    INCLUDING: ClassVar["ExperimentsHoldoutFilterStatus"]
    WAITING_FOR_ANALYSIS: ClassVar["ExperimentsHoldoutFilterStatus"]
    ANALYSING: ClassVar["ExperimentsHoldoutFilterStatus"]
    COMPLETE: ClassVar["ExperimentsHoldoutFilterStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsHoldoutFilterStatus.PENDING = ExperimentsHoldoutFilterStatus("PENDING")
ExperimentsHoldoutFilterStatus.INCLUDING = ExperimentsHoldoutFilterStatus("INCLUDING")
ExperimentsHoldoutFilterStatus.WAITING_FOR_ANALYSIS = ExperimentsHoldoutFilterStatus("WAITING_FOR_ANALYSIS")
ExperimentsHoldoutFilterStatus.ANALYSING = ExperimentsHoldoutFilterStatus("ANALYSING")
ExperimentsHoldoutFilterStatus.COMPLETE = ExperimentsHoldoutFilterStatus("COMPLETE")
