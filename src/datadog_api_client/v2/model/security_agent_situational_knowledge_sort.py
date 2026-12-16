# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentSituationalKnowledgeSort(ModelSimple):
    """
    A sort field, prefixed with `-` for descending.

    :param value: If omitted defaults to "-modified_at". Must be one of ["modified_at", "-modified_at", "expiration_time", "-expiration_time", "status", "-status", "author_uuid", "-author_uuid", "title", "-title"].
    :type value: str
    """

    allowed_values = {
        "modified_at",
        "-modified_at",
        "expiration_time",
        "-expiration_time",
        "status",
        "-status",
        "author_uuid",
        "-author_uuid",
        "title",
        "-title",
    }
    MODIFIED_AT_ASCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    MODIFIED_AT_DESCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    EXPIRATION_TIME_ASCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    EXPIRATION_TIME_DESCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    STATUS_ASCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    STATUS_DESCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    AUTHOR_UUID_ASCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    AUTHOR_UUID_DESCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    TITLE_ASCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]
    TITLE_DESCENDING: ClassVar["SecurityAgentSituationalKnowledgeSort"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentSituationalKnowledgeSort.MODIFIED_AT_ASCENDING = SecurityAgentSituationalKnowledgeSort("modified_at")
SecurityAgentSituationalKnowledgeSort.MODIFIED_AT_DESCENDING = SecurityAgentSituationalKnowledgeSort("-modified_at")
SecurityAgentSituationalKnowledgeSort.EXPIRATION_TIME_ASCENDING = SecurityAgentSituationalKnowledgeSort(
    "expiration_time"
)
SecurityAgentSituationalKnowledgeSort.EXPIRATION_TIME_DESCENDING = SecurityAgentSituationalKnowledgeSort(
    "-expiration_time"
)
SecurityAgentSituationalKnowledgeSort.STATUS_ASCENDING = SecurityAgentSituationalKnowledgeSort("status")
SecurityAgentSituationalKnowledgeSort.STATUS_DESCENDING = SecurityAgentSituationalKnowledgeSort("-status")
SecurityAgentSituationalKnowledgeSort.AUTHOR_UUID_ASCENDING = SecurityAgentSituationalKnowledgeSort("author_uuid")
SecurityAgentSituationalKnowledgeSort.AUTHOR_UUID_DESCENDING = SecurityAgentSituationalKnowledgeSort("-author_uuid")
SecurityAgentSituationalKnowledgeSort.TITLE_ASCENDING = SecurityAgentSituationalKnowledgeSort("title")
SecurityAgentSituationalKnowledgeSort.TITLE_DESCENDING = SecurityAgentSituationalKnowledgeSort("-title")
