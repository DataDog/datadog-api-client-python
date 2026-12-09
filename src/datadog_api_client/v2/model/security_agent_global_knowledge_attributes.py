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
    unset,
    UnsetType,
)


class SecurityAgentGlobalKnowledgeAttributes(ModelNormal):
    validations = {
        "content": {
            "max_length": 10000,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "content": (str,),
            "updated_at": (datetime, none_type),
            "updated_by": (str, none_type),
            "version": (int,),
        }

    attribute_map = {
        "content": "content",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "version": "version",
    }
    read_only_vars = {
        "updated_at",
        "updated_by",
        "version",
    }

    def __init__(
        self_,
        content: str,
        version: int,
        updated_at: Union[datetime, none_type, UnsetType] = unset,
        updated_by: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of the organization's global knowledge document.

        :param content: Markdown or plain-text global knowledge document (maximum 10,000 bytes).
        :type content: str

        :param updated_at: Timestamp of the latest version, or ``null`` when never saved.
        :type updated_at: datetime, none_type, optional

        :param updated_by: UUID of the author of the latest version, or ``null`` when never saved.
        :type updated_by: str, none_type, optional

        :param version: Monotonically increasing version number, or ``0`` when the document has never been saved.
        :type version: int
        """
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        super().__init__(kwargs)

        self_.content = content
        self_.version = version
