# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentInvestigationLineageProcessVerdict(ModelSimple):
    """
    Verdict on the process. Absent when the process has none.

    :param value: Must be one of ["benign", "suspicious", "uninvestigated"].
    :type value: str
    """

    allowed_values = {
        "benign",
        "suspicious",
        "uninvestigated",
    }
    BENIGN: ClassVar["SecurityAgentInvestigationLineageProcessVerdict"]
    SUSPICIOUS: ClassVar["SecurityAgentInvestigationLineageProcessVerdict"]
    UNINVESTIGATED: ClassVar["SecurityAgentInvestigationLineageProcessVerdict"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentInvestigationLineageProcessVerdict.BENIGN = SecurityAgentInvestigationLineageProcessVerdict("benign")
SecurityAgentInvestigationLineageProcessVerdict.SUSPICIOUS = SecurityAgentInvestigationLineageProcessVerdict(
    "suspicious"
)
SecurityAgentInvestigationLineageProcessVerdict.UNINVESTIGATED = SecurityAgentInvestigationLineageProcessVerdict(
    "uninvestigated"
)
