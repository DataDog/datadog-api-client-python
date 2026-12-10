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
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_situational_knowledge_source import (
        SecurityAgentSituationalKnowledgeSource,
    )
    from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
        SecurityAgentSituationalKnowledgeStatus,
    )


class SecurityAgentSituationalKnowledgeEntry(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_source import (
            SecurityAgentSituationalKnowledgeSource,
        )
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "applicable_datasource": (str, none_type),
            "author_uuid": (str,),
            "content": (str,),
            "created_at": (datetime,),
            "expiration_time": (datetime, none_type),
            "knowledge_id": (str,),
            "knowledge_source_id": (str, none_type),
            "modified_at": (datetime,),
            "source": (SecurityAgentSituationalKnowledgeSource,),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
            "tags": ([str],),
            "title": (str, none_type),
            "version": (int,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "author_uuid": "author_uuid",
        "content": "content",
        "created_at": "created_at",
        "expiration_time": "expiration_time",
        "knowledge_id": "knowledge_id",
        "knowledge_source_id": "knowledge_source_id",
        "modified_at": "modified_at",
        "source": "source",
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
        created_at: datetime,
        expiration_time: Union[datetime, none_type],
        knowledge_id: str,
        knowledge_source_id: Union[str, none_type],
        modified_at: datetime,
        source: Union[SecurityAgentSituationalKnowledgeSource, none_type],
        status: SecurityAgentSituationalKnowledgeStatus,
        tags: List[str],
        title: Union[str, none_type],
        version: int,
        **kwargs,
    ):
        """
        A situational knowledge entry.

        :param applicable_datasource: The data source the entry applies to. ``null`` when it applies to every data source.
        :type applicable_datasource: str, none_type

        :param author_uuid: The UUID of the user who saved this version.
        :type author_uuid: str

        :param content: The note Bits Security Analyst reads.
        :type content: str

        :param created_at: When this version was saved. Same as ``modified_at``.
        :type created_at: datetime

        :param expiration_time: When the entry expires. ``null`` when it never expires.
        :type expiration_time: datetime, none_type

        :param knowledge_id: The ID of the entry.
        :type knowledge_id: str

        :param knowledge_source_id: An identifier of where the entry came from. ``null`` when not set.
        :type knowledge_source_id: str, none_type

        :param modified_at: When this version was saved.
        :type modified_at: datetime

        :param source: Read-only. Where an entry Bits Security Analyst learned came from. ``null`` for entries saved by users and when
            the source cannot be resolved.
        :type source: SecurityAgentSituationalKnowledgeSource, none_type

        :param status: The status of an entry. Bits Security Analyst reads ``enabled`` entries only. ``pending_approval`` marks an entry
            Bits Security Analyst suggested, which waits for review. ``deleted`` is only returned by the delete endpoint.
        :type status: SecurityAgentSituationalKnowledgeStatus

        :param tags: The tags of the entry. Empty when the entry has none.
        :type tags: [str]

        :param title: The title of the entry. ``null`` when the entry has none.
        :type title: str, none_type

        :param version: The version of the entry, incremented by each change.
        :type version: int
        """
        super().__init__(kwargs)

        self_.applicable_datasource = applicable_datasource
        self_.author_uuid = author_uuid
        self_.content = content
        self_.created_at = created_at
        self_.expiration_time = expiration_time
        self_.knowledge_id = knowledge_id
        self_.knowledge_source_id = knowledge_source_id
        self_.modified_at = modified_at
        self_.source = source
        self_.status = status
        self_.tags = tags
        self_.title = title
        self_.version = version
