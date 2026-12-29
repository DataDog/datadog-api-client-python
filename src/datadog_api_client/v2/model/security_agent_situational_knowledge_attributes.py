# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_situational_knowledge_author_type import (
        SecurityAgentSituationalKnowledgeAuthorType,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
        SecurityAgentSituationalKnowledgeStatus,
    )


class SecurityAgentSituationalKnowledgeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_author_type import (
            SecurityAgentSituationalKnowledgeAuthorType,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "applicable_datasource": (str, none_type),
            "author_type": (SecurityAgentSituationalKnowledgeAuthorType,),
            "author_uuid": (str,),
            "content": (str,),
            "expiration_time": (datetime, none_type),
            "learned_by_bits": (bool,),
            "modified_at": (datetime,),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
            "tags": ([str],),
            "title": (str, none_type),
            "version": (int,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "author_type": "author_type",
        "author_uuid": "author_uuid",
        "content": "content",
        "expiration_time": "expiration_time",
        "learned_by_bits": "learned_by_bits",
        "modified_at": "modified_at",
        "status": "status",
        "tags": "tags",
        "title": "title",
        "version": "version",
    }

    def __init__(
        self_,
        applicable_datasource: Union[str, none_type],
        author_uuid: str,
        content: str,
        expiration_time: Union[datetime, none_type],
        modified_at: datetime,
        status: SecurityAgentSituationalKnowledgeStatus,
        tags: List[str],
        title: Union[str, none_type],
        version: int,
        author_type: Union[SecurityAgentSituationalKnowledgeAuthorType, UnsetType] = unset,
        learned_by_bits: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a situational knowledge entry (a context entry, shown as Situational Context in Datadog).

        :param applicable_datasource: The data source the entry is about. ``null`` when none is set.
        :type applicable_datasource: str, none_type

        :param author_type: Who saved this version: ``bits`` when Bits Security Analyst wrote the entry and no person has changed it since,
            otherwise ``user``.
        :type author_type: SecurityAgentSituationalKnowledgeAuthorType, optional

        :param author_uuid: The UUID of the user who saved this version. ``00000000-0000-0000-0000-000000000000`` when Bits Security
            Analyst saved it (see ``author_type`` ).
        :type author_uuid: str

        :param content: The note Bits Security Analyst reads.
        :type content: str

        :param expiration_time: When the entry expires. ``null`` when it never expires.
        :type expiration_time: datetime, none_type

        :param learned_by_bits: Whether Bits Security Analyst learned the entry. Stays ``true`` after a person edits it.
        :type learned_by_bits: bool, optional

        :param modified_at: When this version was saved.
        :type modified_at: datetime

        :param status: The status of an entry. Bits Security Analyst reads ``enabled`` entries only. These operations only ever
            return ``enabled`` or ``disabled`` : entries awaiting review in Datadog never appear in them. An entry past its
            ``expiration_time`` keeps its status, and Bits Security Analyst no longer reads it.
        :type status: SecurityAgentSituationalKnowledgeStatus

        :param tags: The tags of the entry. Empty when the entry has none.
        :type tags: [str]

        :param title: The title of the entry. ``null`` when the entry has none.
        :type title: str, none_type

        :param version: The version of the entry, incremented by each change.
        :type version: int
        """
        if author_type is not unset:
            kwargs["author_type"] = author_type
        if learned_by_bits is not unset:
            kwargs["learned_by_bits"] = learned_by_bits
        super().__init__(kwargs)

        self_.applicable_datasource = applicable_datasource
        self_.author_uuid = author_uuid
        self_.content = content
        self_.expiration_time = expiration_time
        self_.modified_at = modified_at
        self_.status = status
        self_.tags = tags
        self_.title = title
        self_.version = version
