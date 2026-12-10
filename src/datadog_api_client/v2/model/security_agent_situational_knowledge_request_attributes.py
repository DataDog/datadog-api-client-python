# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_situational_knowledge_non_deleted_status import (
        SecurityAgentSituationalKnowledgeNonDeletedStatus,
    )


class SecurityAgentSituationalKnowledgeRequestAttributes(ModelNormal):
    validations = {
        "applicable_datasource": {
            "max_length": 100,
        },
        "content": {
            "max_length": 1000,
            "min_length": 1,
        },
        "expected_version": {
            "inclusive_minimum": 1,
        },
        "knowledge_source_id": {
            "max_length": 100,
        },
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_non_deleted_status import (
            SecurityAgentSituationalKnowledgeNonDeletedStatus,
        )

        return {
            "applicable_datasource": (str,),
            "approve": (bool,),
            "content": (str,),
            "expected_version": (int,),
            "expiration_time": (datetime,),
            "knowledge_source_id": (str,),
            "status": (SecurityAgentSituationalKnowledgeNonDeletedStatus,),
            "tags": ([str],),
            "title": (str,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "approve": "approve",
        "content": "content",
        "expected_version": "expected_version",
        "expiration_time": "expiration_time",
        "knowledge_source_id": "knowledge_source_id",
        "status": "status",
        "tags": "tags",
        "title": "title",
    }

    def __init__(
        self_,
        content: str,
        status: SecurityAgentSituationalKnowledgeNonDeletedStatus,
        applicable_datasource: Union[str, UnsetType] = unset,
        approve: Union[bool, UnsetType] = unset,
        expected_version: Union[int, UnsetType] = unset,
        expiration_time: Union[datetime, UnsetType] = unset,
        knowledge_source_id: Union[str, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The fields of a situational knowledge entry to save.

        :param applicable_datasource: The data source the entry applies to, at most 100 bytes. Omit it for every data source.
        :type applicable_datasource: str, optional

        :param approve: Approve a ``pending_approval`` entry. Requires ``status`` ``enabled`` and ``expected_version``.
        :type approve: bool, optional

        :param content: The note Bits Security Analyst reads, at most 1000 bytes. Must not be empty.
        :type content: str

        :param expected_version: The version of the entry the caller reviewed. When set, the request fails with ``409`` if the entry changed
            since. Required to edit or approve a ``pending_approval`` entry.
        :type expected_version: int, optional

        :param expiration_time: When the entry expires, in UTC. A new entry's expiration must be in the future. Omit it for an entry that
            never expires.
        :type expiration_time: datetime, optional

        :param knowledge_source_id: An identifier of where the entry came from, at most 100 bytes.
        :type knowledge_source_id: str, optional

        :param status: A status other than ``deleted``. To save: a new entry must be ``enabled`` or ``disabled`` , and ``pending_approval``
            is only accepted when updating an entry that is already pending.
        :type status: SecurityAgentSituationalKnowledgeNonDeletedStatus

        :param tags: The tags of the entry, at most 20 of at most 60 bytes each.
        :type tags: [str], optional

        :param title: The title of the entry, at most 200 bytes. A blank title is saved as none.
        :type title: str, optional
        """
        if applicable_datasource is not unset:
            kwargs["applicable_datasource"] = applicable_datasource
        if approve is not unset:
            kwargs["approve"] = approve
        if expected_version is not unset:
            kwargs["expected_version"] = expected_version
        if expiration_time is not unset:
            kwargs["expiration_time"] = expiration_time
        if knowledge_source_id is not unset:
            kwargs["knowledge_source_id"] = knowledge_source_id
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)

        self_.content = content
        self_.status = status
