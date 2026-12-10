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
    from datadog_api_client.v2.model.security_agent_settings_attributes import SecurityAgentSettingsAttributes
    from datadog_api_client.v2.model.security_agent_settings_type import SecurityAgentSettingsType


class SecurityAgentSettingsData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_settings_attributes import SecurityAgentSettingsAttributes
        from datadog_api_client.v2.model.security_agent_settings_type import SecurityAgentSettingsType

        return {
            "attributes": (SecurityAgentSettingsAttributes,),
            "id": (str,),
            "type": (SecurityAgentSettingsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: SecurityAgentSettingsAttributes, id: str, type: SecurityAgentSettingsType, **kwargs
    ):
        """
        Bits Security Analyst settings resource object.

        :param attributes: Organization settings for Bits Security Analyst.
        :type attributes: SecurityAgentSettingsAttributes

        :param id: Deterministic identifier for the organization settings singleton ( ``settings`` ).
        :type id: str

        :param type: Resource type for Bits Security Analyst settings.
        :type type: SecurityAgentSettingsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
