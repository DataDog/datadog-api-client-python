# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_bits_ai.v2.model.security_agent_investigation_counts_data import (
        SecurityAgentInvestigationCountsData,
    )


class SecurityAgentInvestigationCountsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.security_agent_investigation_counts_data import (
            SecurityAgentInvestigationCountsData,
        )

        return {
            "data": (SecurityAgentInvestigationCountsData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentInvestigationCountsData, **kwargs):
        """
        Completed investigations counted by the values of one field.

        :param data: Counts of completed investigations.
        :type data: SecurityAgentInvestigationCountsData
        """
        super().__init__(kwargs)

        self_.data = data
