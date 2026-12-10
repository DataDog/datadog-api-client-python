# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
        SecurityAgentSituationalKnowledgeStatus,
    )


class SecurityAgentSituationalKnowledgeCount(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "author_uuid": (str,),
            "count": (int,),
            "expired": (bool,),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
        }

    attribute_map = {
        "author_uuid": "author_uuid",
        "count": "count",
        "expired": "expired",
        "status": "status",
    }

    def __init__(
        self_,
        count: int,
        author_uuid: Union[str, UnsetType] = unset,
        expired: Union[bool, UnsetType] = unset,
        status: Union[SecurityAgentSituationalKnowledgeStatus, UnsetType] = unset,
        **kwargs,
    ):
        """
        The number of entries in one group. Only the grouped-by fields are set.

        :param author_uuid: The UUID of the user who saved the entries, when grouping by ``author_uuid``.
        :type author_uuid: str, optional

        :param count: The number of entries in the group.
        :type count: int

        :param expired: Whether the entries are expired, when grouping by ``expired``.
        :type expired: bool, optional

        :param status: The status of an entry. Bits Security Analyst reads ``enabled`` entries only. ``pending_approval`` marks an entry
            Bits Security Analyst suggested, which waits for review. ``deleted`` is only returned by the delete endpoint.
        :type status: SecurityAgentSituationalKnowledgeStatus, optional
        """
        if author_uuid is not unset:
            kwargs["author_uuid"] = author_uuid
        if expired is not unset:
            kwargs["expired"] = expired
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)

        self_.count = count
