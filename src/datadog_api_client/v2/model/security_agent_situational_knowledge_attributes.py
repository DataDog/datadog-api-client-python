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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_entry import (
        SecurityAgentSituationalKnowledgeEntry,
    )


class SecurityAgentSituationalKnowledgeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_entry import (
            SecurityAgentSituationalKnowledgeEntry,
        )

        return {
            "entry": (SecurityAgentSituationalKnowledgeEntry,),
            "max_contents_length": (int,),
            "max_title_length": (int,),
            "org_id": (int,),
        }

    attribute_map = {
        "entry": "entry",
        "max_contents_length": "max_contents_length",
        "max_title_length": "max_title_length",
        "org_id": "org_id",
    }

    def __init__(
        self_,
        entry: SecurityAgentSituationalKnowledgeEntry,
        max_contents_length: int,
        max_title_length: int,
        org_id: int,
        **kwargs,
    ):
        """
        Attributes of a situational knowledge entry response.

        :param entry: A situational knowledge entry.
        :type entry: SecurityAgentSituationalKnowledgeEntry

        :param max_contents_length: The maximum length of an entry's ``content`` , in bytes.
        :type max_contents_length: int

        :param max_title_length: The maximum length of an entry's ``title`` , in bytes.
        :type max_title_length: int

        :param org_id: The organization ID.
        :type org_id: int
        """
        super().__init__(kwargs)

        self_.entry = entry
        self_.max_contents_length = max_contents_length
        self_.max_title_length = max_title_length
        self_.org_id = org_id
