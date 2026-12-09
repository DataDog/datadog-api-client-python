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


class SecurityAgentGuidanceUpdateAttributes(ModelNormal):
    validations = {
        "content": {
            "max_length": 30000,
        },
        "expected_version": {
            "inclusive_minimum": 1,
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
            "expected_version": (int,),
            "name": (str,),
            "status": (SecurityAgentGuidanceStatus,),
            "tags": ([str],),
        }

    attribute_map = {
        "content": "content",
        "expected_version": "expected_version",
        "name": "name",
        "status": "status",
        "tags": "tags",
    }

    def __init__(
        self_,
        content: Union[str, UnsetType] = unset,
        expected_version: Union[int, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        status: Union[SecurityAgentGuidanceStatus, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for partially updating a guidance entry.

        :param content: Updated guidance instructions or playbook content (maximum 30,000 Unicode characters).
        :type content: str, optional

        :param expected_version: Optional version number for optimistic locking. Returns ``409 Conflict`` if the entry changed.
        :type expected_version: int, optional

        :param name: Updated unique name of the guidance entry (maximum 200 bytes).
        :type name: str, optional

        :param status: Status of a guidance entry ( ``enabled`` or ``disabled`` ).
        :type status: SecurityAgentGuidanceStatus, optional

        :param tags: Updated signal-tag scopes ( ``key:value`` or ``key:*`` , up to 20 tags, 60 bytes each), stored in lowercase.
        :type tags: [str], optional
        """
        if content is not unset:
            kwargs["content"] = content
        if expected_version is not unset:
            kwargs["expected_version"] = expected_version
        if name is not unset:
            kwargs["name"] = name
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)
