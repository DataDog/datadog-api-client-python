# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeGroupBy(ModelSimple):
    """
    A field to group entry counts by.

    :param value: Must be one of ["status", "expired", "author_uuid"].
    :type value: str
    """

    allowed_values = {
        "status",
        "expired",
        "author_uuid",
    }
    STATUS: ClassVar["SecurityAgentSituationalKnowledgeGroupBy"]
    EXPIRED: ClassVar["SecurityAgentSituationalKnowledgeGroupBy"]
    AUTHOR_UUID: ClassVar["SecurityAgentSituationalKnowledgeGroupBy"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeGroupBy.STATUS = SecurityAgentSituationalKnowledgeGroupBy("status")
SecurityAgentSituationalKnowledgeGroupBy.EXPIRED = SecurityAgentSituationalKnowledgeGroupBy("expired")
SecurityAgentSituationalKnowledgeGroupBy.AUTHOR_UUID = SecurityAgentSituationalKnowledgeGroupBy("author_uuid")
