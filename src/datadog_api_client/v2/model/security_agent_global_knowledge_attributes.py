# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
)


class SecurityAgentGlobalKnowledgeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "author_uuid": (str, none_type),
            "content": (str,),
            "created_at": (datetime, none_type),
            "knowledge_id": (str, none_type),
            "max_contents_length": (int,),
            "modified_at": (datetime, none_type),
            "org_id": (int,),
            "version": (int,),
        }

    attribute_map = {
        "author_uuid": "author_uuid",
        "content": "content",
        "created_at": "created_at",
        "knowledge_id": "knowledge_id",
        "max_contents_length": "max_contents_length",
        "modified_at": "modified_at",
        "org_id": "org_id",
        "version": "version",
    }

    def __init__(
        self_,
        author_uuid: Union[str, none_type],
        content: str,
        created_at: Union[datetime, none_type],
        knowledge_id: Union[str, none_type],
        max_contents_length: int,
        modified_at: Union[datetime, none_type],
        org_id: int,
        version: int,
        **kwargs,
    ):
        """
        Attributes of the organization's global knowledge.

        :param author_uuid: UUID of the user who saved this version. ``null`` when the organization never saved it.
        :type author_uuid: str, none_type

        :param content: The document, in Markdown. Empty when the organization never saved it or cleared it.
        :type content: str

        :param created_at: When this version was saved. Same as ``modified_at``. ``null`` when the organization never saved it.
        :type created_at: datetime, none_type

        :param knowledge_id: ID of the document. ``null`` when the organization never saved it.
        :type knowledge_id: str, none_type

        :param max_contents_length: The maximum length of ``content`` , in bytes.
        :type max_contents_length: int

        :param modified_at: When this version was saved. ``null`` when the organization never saved it.
        :type modified_at: datetime, none_type

        :param org_id: The organization ID.
        :type org_id: int

        :param version: Version of the document, incremented by each change. ``0`` when the organization never saved it.
        :type version: int
        """
        super().__init__(kwargs)

        self_.author_uuid = author_uuid
        self_.content = content
        self_.created_at = created_at
        self_.knowledge_id = knowledge_id
        self_.max_contents_length = max_contents_length
        self_.modified_at = modified_at
        self_.org_id = org_id
        self_.version = version
