# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
        SecurityAgentProceduralKnowledgeStatus,
    )


class SecurityAgentProceduralKnowledgeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
            SecurityAgentProceduralKnowledgeStatus,
        )

        return {
            "author_uuid": (str,),
            "content": (str,),
            "modified_at": (datetime,),
            "name": (str,),
            "status": (SecurityAgentProceduralKnowledgeStatus,),
            "tags": ([str],),
            "version": (int,),
        }

    attribute_map = {
        "author_uuid": "author_uuid",
        "content": "content",
        "modified_at": "modified_at",
        "name": "name",
        "status": "status",
        "tags": "tags",
        "version": "version",
    }

    def __init__(
        self_,
        author_uuid: str,
        content: str,
        modified_at: datetime,
        name: str,
        status: SecurityAgentProceduralKnowledgeStatus,
        tags: List[str],
        version: int,
        **kwargs,
    ):
        """
        Attributes of a procedure, also called a playbook.

        :param author_uuid: The UUID of the user who saved this version.
        :type author_uuid: str

        :param content: The steps Bits Security Analyst follows.
        :type content: str

        :param modified_at: When this version was saved.
        :type modified_at: datetime

        :param name: The name of the procedure, unique in the organization.
        :type name: str

        :param status: The status of a procedure. Bits Security Analyst follows ``enabled`` procedures only. These operations only
            ever return ``enabled`` or ``disabled`` : entries awaiting review in Datadog never appear in them.
        :type status: SecurityAgentProceduralKnowledgeStatus

        :param tags: The signal tags the procedure applies to, as ``key:value`` or ``key:*`` , in lowercase. Empty when the procedure
            applies to every investigation.
        :type tags: [str]

        :param version: The version of the procedure, incremented by each change.
        :type version: int
        """
        super().__init__(kwargs)

        self_.author_uuid = author_uuid
        self_.content = content
        self_.modified_at = modified_at
        self_.name = name
        self_.status = status
        self_.tags = tags
        self_.version = version
