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
    from datadog_api_client.v2.model.security_agent_skill_update_attributes import SecurityAgentSkillUpdateAttributes
    from datadog_api_client.v2.model.security_agent_skill_type import SecurityAgentSkillType


class SecurityAgentSkillUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_skill_update_attributes import (
            SecurityAgentSkillUpdateAttributes,
        )
        from datadog_api_client.v2.model.security_agent_skill_type import SecurityAgentSkillType

        return {
            "attributes": (SecurityAgentSkillUpdateAttributes,),
            "id": (str,),
            "type": (SecurityAgentSkillType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: SecurityAgentSkillUpdateAttributes, id: str, type: SecurityAgentSkillType, **kwargs
    ):
        """
        The skill to save.

        :param attributes: Attributes that replace a skill, also called a playbook.
        :type attributes: SecurityAgentSkillUpdateAttributes

        :param id: The ID of the skill. It must match the ID in the path. A request without it returns ``400``.
        :type id: str

        :param type: Type of the skill resource.
        :type type: SecurityAgentSkillType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
