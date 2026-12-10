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
    from datadog_api_client.v2.model.security_agent_settings_update_attributes import (
        SecurityAgentSettingsUpdateAttributes,
    )
    from datadog_api_client.v2.model.security_agent_settings_type import SecurityAgentSettingsType


class SecurityAgentSettingsUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_settings_update_attributes import (
            SecurityAgentSettingsUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_settings_type import SecurityAgentSettingsType

        return {
            "attributes": (SecurityAgentSettingsUpdateAttributes,),
            "type": (SecurityAgentSettingsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: SecurityAgentSettingsUpdateAttributes, type: SecurityAgentSettingsType, **kwargs):
        """
        Request data object for updating Bits Security Analyst settings.

        :param attributes: Attributes to partially update on Bits Security Analyst organization settings.
        :type attributes: SecurityAgentSettingsUpdateAttributes

        :param type: Resource type for Bits Security Analyst settings.
        :type type: SecurityAgentSettingsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
