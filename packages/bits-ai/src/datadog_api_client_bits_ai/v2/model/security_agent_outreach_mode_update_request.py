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
    from datadog_api_client_bits_ai.v2.model.security_agent_outreach_mode_update_data import (
        SecurityAgentOutreachModeUpdateData,
    )


class SecurityAgentOutreachModeUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.security_agent_outreach_mode_update_data import (
            SecurityAgentOutreachModeUpdateData,
        )

        return {
            "data": (SecurityAgentOutreachModeUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityAgentOutreachModeUpdateData, **kwargs):
        """
        Request to set the organization's outreach mode.

        :param data: Data of a mode-only policy update request.
        :type data: SecurityAgentOutreachModeUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
