# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_guidance_status import SecurityAgentGuidanceStatus


class SecurityAgentGuidanceCreateAttributes(ModelNormal):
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
            "name": (str,),
            "status": (SecurityAgentGuidanceStatus,),
            "tags": ([str],),
        }

    attribute_map = {
        "content": "content",
        "name": "name",
        "status": "status",
        "tags": "tags",
    }

    def __init__(
        self_,
        content: str,
        name: str,
        status: Union[SecurityAgentGuidanceStatus, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a guidance entry.

        :param content: Guidance instructions or playbook content (maximum 30,000 Unicode characters).
        :type content: str

        :param name: Unique name of the guidance entry (maximum 200 bytes).
        :type name: str

        :param status: Status of a guidance entry ( ``enabled`` or ``disabled`` ).
        :type status: SecurityAgentGuidanceStatus, optional

        :param tags: Optional signal-tag scopes ( ``key:value`` or ``key:*`` , up to 20 tags, 60 bytes each), stored in lowercase. Omit or pass an empty array for unscoped guidance (maximum 5 enabled unscoped entries per organization).
        :type tags: [str], optional
        """
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.content = content
        self_.name = name
