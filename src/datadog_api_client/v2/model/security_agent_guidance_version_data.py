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
    from datadog_api_client.v2.model.security_agent_guidance_version_attributes import (
        SecurityAgentGuidanceVersionAttributes,
    )
    from datadog_api_client.v2.model.security_agent_guidance_version_type import SecurityAgentGuidanceVersionType


class SecurityAgentGuidanceVersionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_guidance_version_attributes import (
            SecurityAgentGuidanceVersionAttributes,
        )
        from datadog_api_client.v2.model.security_agent_guidance_version_type import SecurityAgentGuidanceVersionType

        return {
            "attributes": (SecurityAgentGuidanceVersionAttributes,),
            "id": (str,),
            "type": (SecurityAgentGuidanceVersionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityAgentGuidanceVersionAttributes,
        id: str,
        type: SecurityAgentGuidanceVersionType,
        **kwargs,
    ):
        """
        A single guidance version entry.

        :param attributes: Attributes of a single guidance version.
        :type attributes: SecurityAgentGuidanceVersionAttributes

        :param id: Identifier for the version entry ( ``<guidance_id>:<version>`` ).
        :type id: str

        :param type: Resource type for a Bits Security Analyst guidance version.
        :type type: SecurityAgentGuidanceVersionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
