# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TicketCreationTarget(ModelSimple):
    """
    The ticketing system to create tickets in. `case_management` is Datadog Work Management, formerly called Case Management.

    :param value: Must be one of ["jira", "case_management", "linear"].
    :type value: str
    """

    allowed_values = {
        "jira",
        "case_management",
        "linear",
    }
    JIRA: ClassVar["TicketCreationTarget"]
    CASE_MANAGEMENT: ClassVar["TicketCreationTarget"]
    LINEAR: ClassVar["TicketCreationTarget"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TicketCreationTarget.JIRA = TicketCreationTarget("jira")
TicketCreationTarget.CASE_MANAGEMENT = TicketCreationTarget("case_management")
TicketCreationTarget.LINEAR = TicketCreationTarget("linear")
