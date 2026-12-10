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
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
        SecurityAgentProceduralKnowledgeStatus,
    )


class SecurityAgentProceduralKnowledgeRequestAttributes(ModelNormal):
    validations = {
        "content": {
            "max_length": 30000,
            "min_length": 1,
        },
        "name": {
            "min_length": 1,
        },
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_status import (
            SecurityAgentProceduralKnowledgeStatus,
        )

        return {
            "content": (str,),
            "name": (str,),
            "status": (SecurityAgentProceduralKnowledgeStatus,),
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
        status: Union[SecurityAgentProceduralKnowledgeStatus, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        The fields of a procedure to save.

        :param content: The steps Bits Security Analyst follows, at most 30000 Unicode code points. Must not be empty.
        :type content: str

        :param name: The name of the procedure, at most 200 bytes, unique in the organization. Must not be blank.
        :type name: str

        :param status: The status of a procedure. Bits Security Analyst follows ``enabled`` procedures only.
        :type status: SecurityAgentProceduralKnowledgeStatus, optional

        :param tags: The signal tags the procedure applies to, at most 20, each ``key:value`` or ``key:*`` of at most 60 bytes. Omit
            them or send an empty list for a procedure that applies to every investigation. On update, omitted tags keep
            their current value.
        :type tags: [str], optional
        """
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.content = content
        self_.name = name
