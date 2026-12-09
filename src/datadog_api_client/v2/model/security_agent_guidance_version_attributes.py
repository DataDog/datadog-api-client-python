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
    from datadog_api_client.v2.model.security_agent_guidance_status import SecurityAgentGuidanceStatus


class SecurityAgentGuidanceVersionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_guidance_status import SecurityAgentGuidanceStatus

        return {
            "content": (str,),
            "created_at": (datetime,),
            "created_by": (str,),
            "name": (str,),
            "status": (SecurityAgentGuidanceStatus,),
            "tags": ([str],),
            "version": (int,),
        }

    attribute_map = {
        "content": "content",
        "created_at": "created_at",
        "created_by": "created_by",
        "name": "name",
        "status": "status",
        "tags": "tags",
        "version": "version",
    }

    def __init__(
        self_,
        content: str,
        created_at: datetime,
        created_by: str,
        name: str,
        status: SecurityAgentGuidanceStatus,
        version: int,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a single guidance version.

        :param content: Guidance content at this version.
        :type content: str

        :param created_at: Timestamp when this version was created.
        :type created_at: datetime

        :param created_by: UUID of the author who created this version.
        :type created_by: str

        :param name: Guidance name at this version.
        :type name: str

        :param status: Status of a guidance entry ( ``enabled`` or ``disabled`` ).
        :type status: SecurityAgentGuidanceStatus

        :param tags: Signal-tag scopes at this version.
        :type tags: [str], optional

        :param version: Version number.
        :type version: int
        """
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.content = content
        self_.created_at = created_at
        self_.created_by = created_by
        self_.name = name
        self_.status = status
        self_.version = version
