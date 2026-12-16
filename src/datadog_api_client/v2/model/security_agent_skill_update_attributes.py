# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_skill_status import SecurityAgentSkillStatus


class SecurityAgentSkillUpdateAttributes(ModelNormal):
    validations = {
        "content": {
            "max_length": 30000,
            "min_length": 1,
        },
        "name": {
            "max_length": 200,
            "min_length": 1,
        },
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_skill_status import SecurityAgentSkillStatus

        return {
            "content": (str,),
            "name": (str,),
            "status": (SecurityAgentSkillStatus,),
            "tags": ([str],),
        }

    attribute_map = {
        "content": "content",
        "name": "name",
        "status": "status",
        "tags": "tags",
    }

    def __init__(
        self_,
        content: str,
        name: str,
        status: SecurityAgentSkillStatus,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes that replace a skill, also called a playbook.

        :param content: The steps Bits Security Analyst follows, at most 30000 characters. NUL characters return ``400``. Content that
            another entry already has, including one awaiting review in Datadog, returns ``409``.
        :type content: str

        :param name: The name of the skill, at most 200 characters, unique in the organization. An empty name, or one with
            leading or trailing whitespace, returns ``400``. A name that another skill has returns ``409``.
        :type name: str

        :param status: The status of a skill. Bits Security Analyst follows ``enabled`` skills only. These operations only
            ever return ``enabled`` or ``disabled`` : entries awaiting review in Datadog never appear in them.
        :type status: SecurityAgentSkillStatus

        :param tags: The signal tags the skill applies to, at most 20, each ``key:value`` or ``key:*`` of at most 60 characters.
            Unlike situational tags, which are free-form and keep their case, skill tags must be lowercase: a tag
            with an uppercase letter returns ``400`` , including a non-ASCII one such as ``É`` , which the pattern does not
            check. Tags with leading or trailing whitespace return ``400``. Omit tags for a skill that applies to
            every investigation. At most 5 enabled skills can have no tags: one more returns ``409``.
        :type tags: [str], optional
        """
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.content = content
        self_.name = name
        self_.status = status
