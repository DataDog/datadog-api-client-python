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
    from datadog_api_client.v2.model.security_agent_knowledge_provenance import SecurityAgentKnowledgeProvenance
    from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
        SecurityAgentSituationalKnowledgeStatus,
    )


class SecurityAgentSituationalKnowledgeAttributes(ModelNormal):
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
        from datadog_api_client.v2.model.security_agent_knowledge_provenance import SecurityAgentKnowledgeProvenance
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "applicable_datasource": (str, none_type),
            "content": (str,),
            "created_at": (datetime,),
            "expires_at": (datetime, none_type),
            "provenance": (SecurityAgentKnowledgeProvenance,),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
            "tags": ([str],),
            "title": (str, none_type),
            "updated_at": (datetime,),
            "updated_by": (str,),
            "version": (int,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "content": "content",
        "created_at": "created_at",
        "expires_at": "expires_at",
        "provenance": "provenance",
        "status": "status",
        "tags": "tags",
        "title": "title",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "version": "version",
    }
    read_only_vars = {
        "created_at",
        "provenance",
        "updated_at",
        "updated_by",
        "version",
    }

    def __init__(
        self_,
        content: str,
        created_at: datetime,
        status: SecurityAgentSituationalKnowledgeStatus,
        updated_at: datetime,
        updated_by: str,
        version: int,
        applicable_datasource: Union[str, none_type, UnsetType] = unset,
        expires_at: Union[datetime, none_type, UnsetType] = unset,
        provenance: Union[SecurityAgentKnowledgeProvenance, none_type, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a situational knowledge entry.

        :param applicable_datasource: Optional data source scope for the entry (maximum 100 bytes).
        :type applicable_datasource: str, none_type, optional

        :param content: Situational knowledge statement (maximum 1,000 bytes).
        :type content: str

        :param created_at: Timestamp when the entry was created.
        :type created_at: datetime

        :param expires_at: Optional ``RFC3339`` UTC expiration timestamp, or ``null`` if the entry never expires.
        :type expires_at: datetime, none_type, optional

        :param provenance: Read-only provenance information for a learned situational knowledge entry, or ``null`` for manually authored entries.
        :type provenance: SecurityAgentKnowledgeProvenance, none_type, optional

        :param status: Lifecycle status of a situational knowledge entry: ``enabled`` (active during investigations),
            ``disabled`` (paused), or ``pending_approval`` (AI-suggested memory awaiting analyst review).
        :type status: SecurityAgentSituationalKnowledgeStatus

        :param tags: Optional list of up to 20 tags (each up to 60 bytes).
        :type tags: [str], optional

        :param title: Optional short title for the entry (maximum 200 bytes).
        :type title: str, none_type, optional

        :param updated_at: Timestamp when the entry was last updated.
        :type updated_at: datetime

        :param updated_by: UUID of the author of the latest version.
        :type updated_by: str

        :param version: Current monotonically increasing version number.
        :type version: int
        """
        if applicable_datasource is not unset:
            kwargs["applicable_datasource"] = applicable_datasource
        if expires_at is not unset:
            kwargs["expires_at"] = expires_at
        if provenance is not unset:
            kwargs["provenance"] = provenance
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)

        self_.content = content
        self_.created_at = created_at
        self_.status = status
        self_.updated_at = updated_at
        self_.updated_by = updated_by
        self_.version = version
