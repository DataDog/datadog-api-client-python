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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
        SecurityAgentSituationalKnowledgeStatus,
    )


class SecurityAgentSituationalKnowledgeUpdateAttributes(ModelNormal):
    validations = {
        "applicable_datasource": {
            "max_length": 100,
        },
        "content": {
            "max_length": 1000,
        },
        "expected_version": {
            "inclusive_minimum": 1,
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
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "applicable_datasource": (str, none_type),
            "content": (str,),
            "expected_version": (int,),
            "expires_at": (datetime, none_type),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
            "tags": ([str],),
            "title": (str,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "content": "content",
        "expected_version": "expected_version",
        "expires_at": "expires_at",
        "status": "status",
        "tags": "tags",
        "title": "title",
    }

    def __init__(
        self_,
        applicable_datasource: Union[str, none_type, UnsetType] = unset,
        content: Union[str, UnsetType] = unset,
        expected_version: Union[int, UnsetType] = unset,
        expires_at: Union[datetime, none_type, UnsetType] = unset,
        status: Union[SecurityAgentSituationalKnowledgeStatus, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for partially updating a situational knowledge entry.

        :param applicable_datasource: Updated data source scope (maximum 100 bytes). Omit to leave it unchanged, or pass ``null`` to clear it.
        :type applicable_datasource: str, none_type, optional

        :param content: Updated situational knowledge statement (maximum 1,000 bytes).
        :type content: str, optional

        :param expected_version: Version number for optimistic locking. Returns ``409 Conflict`` if the entry changed.
            Required when approving a ``pending_approval`` entry; an approval without it returns ``400 Bad Request``.
        :type expected_version: int, optional

        :param expires_at: Updated ``RFC3339`` UTC expiration timestamp. Omit to leave it unchanged, or pass ``null`` to clear it so the entry never expires.
        :type expires_at: datetime, none_type, optional

        :param status: Lifecycle status of a situational knowledge entry: ``enabled`` (active during investigations),
            ``disabled`` (paused), or ``pending_approval`` (AI-suggested memory awaiting analyst review).
        :type status: SecurityAgentSituationalKnowledgeStatus, optional

        :param tags: Updated list of up to 20 tags (each up to 60 bytes).
        :type tags: [str], optional

        :param title: Updated short title (maximum 200 bytes). Omit to leave it unchanged.
        :type title: str, optional
        """
        if applicable_datasource is not unset:
            kwargs["applicable_datasource"] = applicable_datasource
        if content is not unset:
            kwargs["content"] = content
        if expected_version is not unset:
            kwargs["expected_version"] = expected_version
        if expires_at is not unset:
            kwargs["expires_at"] = expires_at
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)
