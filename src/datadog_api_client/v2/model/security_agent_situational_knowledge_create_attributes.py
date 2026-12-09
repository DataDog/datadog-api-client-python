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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_create_status import (
        SecurityAgentSituationalKnowledgeCreateStatus,
    )


class SecurityAgentSituationalKnowledgeCreateAttributes(ModelNormal):
    validations = {
        "applicable_datasource": {
            "max_length": 100,
        },
        "content": {
            "max_length": 1000,
        },
        "tags": {
            "max_items": 20,
        },
        "title": {
            "max_length": 200,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_create_status import (
            SecurityAgentSituationalKnowledgeCreateStatus,
        )

        return {
            "applicable_datasource": (str, none_type),
            "content": (str,),
            "expires_at": (datetime, none_type),
            "status": (SecurityAgentSituationalKnowledgeCreateStatus,),
            "tags": ([str],),
            "title": (str,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "content": "content",
        "expires_at": "expires_at",
        "status": "status",
        "tags": "tags",
        "title": "title",
    }

    def __init__(
        self_,
        content: str,
        applicable_datasource: Union[str, none_type, UnsetType] = unset,
        expires_at: Union[datetime, none_type, UnsetType] = unset,
        status: Union[SecurityAgentSituationalKnowledgeCreateStatus, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a situational knowledge entry.

        :param applicable_datasource: Optional data source scope for the entry (maximum 100 bytes).
        :type applicable_datasource: str, none_type, optional

        :param content: Situational knowledge statement (maximum 1,000 bytes).
        :type content: str

        :param expires_at: Optional ``RFC3339`` UTC expiration timestamp in the future, or ``null`` if the entry never expires.
        :type expires_at: datetime, none_type, optional

        :param status: Initial status of a new situational knowledge entry, ``enabled`` (active during investigations) or ``disabled`` (paused).
        :type status: SecurityAgentSituationalKnowledgeCreateStatus, optional

        :param tags: Optional list of up to 20 tags (each up to 60 bytes).
        :type tags: [str], optional

        :param title: Optional short title for the entry (maximum 200 bytes).
        :type title: str, optional
        """
        if applicable_datasource is not unset:
            kwargs["applicable_datasource"] = applicable_datasource
        if expires_at is not unset:
            kwargs["expires_at"] = expires_at
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)

        self_.content = content
