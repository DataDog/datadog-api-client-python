# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


class SecurityAgentGlobalKnowledgeVersionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "content": (str,),
            "created_at": (datetime,),
            "created_by": (str,),
            "version": (int,),
        }

    attribute_map = {
        "content": "content",
        "created_at": "created_at",
        "created_by": "created_by",
        "version": "version",
    }

    def __init__(self_, content: str, created_at: datetime, created_by: str, version: int, **kwargs):
        """
        Attributes of a single global knowledge version.

        :param content: Document content captured in this version.
        :type content: str

        :param created_at: Timestamp when this version was created.
        :type created_at: datetime

        :param created_by: UUID of the author who created this version.
        :type created_by: str

        :param version: Version number.
        :type version: int
        """
        super().__init__(kwargs)

        self_.content = content
        self_.created_at = created_at
        self_.created_by = created_by
        self_.version = version
