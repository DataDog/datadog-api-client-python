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


class SecurityAgentGuidanceAttributes(ModelNormal):
    validations = {
        "content": {
            "max_length": 30000,
        },
        "name": {
            "max_length": 200,
        },
        "tags": {
            "max_items": 20,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_guidance_status import SecurityAgentGuidanceStatus

        return {
            "content": (str,),
            "created_at": (datetime,),
            "name": (str,),
            "status": (SecurityAgentGuidanceStatus,),
            "tags": ([str],),
            "updated_at": (datetime,),
            "updated_by": (str,),
            "version": (int,),
        }

    attribute_map = {
        "content": "content",
        "created_at": "created_at",
        "name": "name",
        "status": "status",
        "tags": "tags",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "version": "version",
    }
    read_only_vars = {
        "created_at",
        "updated_at",
        "updated_by",
        "version",
    }

    def __init__(
        self_,
        content: str,
        created_at: datetime,
        name: str,
        status: SecurityAgentGuidanceStatus,
        updated_at: datetime,
        updated_by: str,
        version: int,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a Bits Security Analyst guidance entry.

        :param content: Guidance instructions or playbook content (maximum 30,000 Unicode characters).
        :type content: str

        :param created_at: Timestamp when the guidance entry was created.
        :type created_at: datetime

        :param name: Unique name of the guidance entry (maximum 200 bytes).
        :type name: str

        :param status: Status of a guidance entry ( ``enabled`` or ``disabled`` ).
        :type status: SecurityAgentGuidanceStatus

        :param tags: Signal-tag scopes ( ``key:value`` or ``key:*`` , up to 20 tags, 60 bytes each). Empty for unscoped guidance.
        :type tags: [str], optional

        :param updated_at: Timestamp when the guidance entry was last updated.
        :type updated_at: datetime

        :param updated_by: UUID of the author of the latest version.
        :type updated_by: str

        :param version: Current monotonically increasing version number.
        :type version: int
        """
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.content = content
        self_.created_at = created_at
        self_.name = name
        self_.status = status
        self_.updated_at = updated_at
        self_.updated_by = updated_by
        self_.version = version
