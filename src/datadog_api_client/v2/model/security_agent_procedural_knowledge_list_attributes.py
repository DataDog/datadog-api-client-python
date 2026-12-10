# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_procedural_knowledge_entry import (
        SecurityAgentProceduralKnowledgeEntry,
    )


class SecurityAgentProceduralKnowledgeListAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_procedural_knowledge_entry import (
            SecurityAgentProceduralKnowledgeEntry,
        )

        return {
            "entries": ([SecurityAgentProceduralKnowledgeEntry],),
            "max_contents_length": (int,),
            "max_name_length": (int,),
            "org_id": (int,),
        }

    attribute_map = {
        "entries": "entries",
        "max_contents_length": "max_contents_length",
        "max_name_length": "max_name_length",
        "org_id": "org_id",
    }

    def __init__(
        self_,
        entries: List[SecurityAgentProceduralKnowledgeEntry],
        max_contents_length: int,
        max_name_length: int,
        org_id: int,
        **kwargs,
    ):
        """
        Attributes of the organization's procedures.

        :param entries: The procedures.
        :type entries: [SecurityAgentProceduralKnowledgeEntry]

        :param max_contents_length: The maximum length of a procedure's ``content`` , in Unicode code points.
        :type max_contents_length: int

        :param max_name_length: The maximum length of a procedure's ``name`` , in bytes.
        :type max_name_length: int

        :param org_id: The organization ID.
        :type org_id: int
        """
        super().__init__(kwargs)

        self_.entries = entries
        self_.max_contents_length = max_contents_length
        self_.max_name_length = max_name_length
        self_.org_id = org_id
