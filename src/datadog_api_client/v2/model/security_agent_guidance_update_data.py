# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_guidance_update_attributes import (
        SecurityAgentGuidanceUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_guidance_type import SecurityAgentGuidanceType


class SecurityAgentGuidanceUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_guidance_update_attributes import (
            SecurityAgentGuidanceUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_guidance_type import SecurityAgentGuidanceType

        return {
            "attributes": (SecurityAgentGuidanceUpdateAttributes,),
            "type": (SecurityAgentGuidanceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: SecurityAgentGuidanceUpdateAttributes, type: SecurityAgentGuidanceType, **kwargs):
        """
        Request data for updating a guidance entry.

        :param attributes: Attributes for partially updating a guidance entry.
        :type attributes: SecurityAgentGuidanceUpdateAttributes

        :param type: Resource type for Bits Security Analyst guidance.
        :type type: SecurityAgentGuidanceType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
