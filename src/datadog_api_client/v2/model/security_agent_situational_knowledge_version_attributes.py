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


class SecurityAgentSituationalKnowledgeVersionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "content": (str,),
            "created_at": (datetime,),
            "created_by": (str,),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
            "tags": ([str],),
            "title": (str, none_type),
            "version": (int,),
        }

    attribute_map = {
        "content": "content",
        "created_at": "created_at",
        "created_by": "created_by",
        "status": "status",
        "tags": "tags",
        "title": "title",
        "version": "version",
    }

    def __init__(
        self_,
        content: str,
        created_at: datetime,
        created_by: str,
        status: SecurityAgentSituationalKnowledgeStatus,
        version: int,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a single situational knowledge version.

        :param content: Statement content at this version.
        :type content: str

        :param created_at: Timestamp when this version was created.
        :type created_at: datetime

        :param created_by: UUID of the author who created this version.
        :type created_by: str

        :param status: Lifecycle status of a situational knowledge entry: ``enabled`` (active during investigations),
            ``disabled`` (paused), or ``pending_approval`` (AI-suggested memory awaiting analyst review).
        :type status: SecurityAgentSituationalKnowledgeStatus

        :param tags: Tags at this version.
        :type tags: [str], optional

        :param title: Short title at this version.
        :type title: str, none_type, optional

        :param version: Version number.
        :type version: int
        """
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)

        self_.content = content
        self_.created_at = created_at
        self_.created_by = created_by
        self_.status = status
        self_.version = version
