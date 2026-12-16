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
            "modified_at": (datetime, none_type),
            "version": (int,),
        }

    attribute_map = {
        "author_uuid": "author_uuid",
        "content": "content",
        "modified_at": "modified_at",
        "version": "version",
    }

    def __init__(
        self_,
        author_uuid: Union[str, none_type],
        content: str,
        modified_at: Union[datetime, none_type],
        version: int,
        **kwargs,
    ):
        """
        Attributes of the global knowledge, shown as General Org Context in Datadog.

        :param author_uuid: The UUID of the user who saved this version. ``null`` when the organization never saved one.
        :type author_uuid: str, none_type

        :param content: The document Bits Security Analyst reads. Empty when the organization never saved one.
        :type content: str

        :param modified_at: When this version was saved. ``null`` when the organization never saved one.
        :type modified_at: datetime, none_type

        :param version: The version of the document, incremented by each change. Saving the current content again does not change
            it. ``0`` when the organization never saved one.
        :type version: int
        """
        super().__init__(kwargs)

        self_.author_uuid = author_uuid
        self_.content = content
        self_.modified_at = modified_at
        self_.version = version
