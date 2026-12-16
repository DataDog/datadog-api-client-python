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
    from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
        SecurityAgentSituationalKnowledgeStatus,
    )


class SecurityAgentSituationalKnowledgeUpdateAttributes(ModelNormal):
    validations = {
        "applicable_datasource": {
            "max_length": 100,
            "min_length": 1,
        },
        "content": {
            "max_length": 1000,
            "min_length": 1,
        },
        "tags": {
            "max_items": 20,
        },
        "title": {
            "max_length": 200,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
            SecurityAgentSituationalKnowledgeStatus,
        )

        return {
            "applicable_datasource": (str,),
            "content": (str,),
            "expiration_time": (datetime,),
            "status": (SecurityAgentSituationalKnowledgeStatus,),
            "tags": ([str],),
            "title": (str,),
        }

    attribute_map = {
        "applicable_datasource": "applicable_datasource",
        "content": "content",
        "expiration_time": "expiration_time",
        "status": "status",
        "tags": "tags",
        "title": "title",
    }

    def __init__(
        self_,
        content: str,
        status: SecurityAgentSituationalKnowledgeStatus,
        applicable_datasource: Union[str, UnsetType] = unset,
        expiration_time: Union[datetime, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes that replace a situational knowledge entry (a context entry, shown as Situational Context in
        Datadog).

        :param applicable_datasource: The data source the entry is about, for example ``cloudtrail`` , at most 100 characters. Investigations read
            every enabled entry whatever this value is. An empty value, or one with leading or trailing whitespace,
            returns ``400``. Omit it when the entry is not about one data source.
        :type applicable_datasource: str, optional

        :param content: The note Bits Security Analyst reads, at most 1000 characters. Content that another entry already has,
            including one awaiting review in Datadog, returns ``409``.
        :type content: str

        :param expiration_time: When the entry expires, stored in UTC. It must be in the future when creating. Omit it to never expire.
        :type expiration_time: datetime, optional

        :param status: The status of an entry. Bits Security Analyst reads ``enabled`` entries only. These operations only ever
            return ``enabled`` or ``disabled`` : entries awaiting review in Datadog never appear in them. An entry past its
            ``expiration_time`` keeps its status, and Bits Security Analyst no longer reads it.
        :type status: SecurityAgentSituationalKnowledgeStatus

        :param tags: The tags of the entry, at most 20. Situational tags are free-form labels that keep their case: each is at
            most 60 characters, not empty, and without leading or trailing whitespace. Unlike skill tags, they need
            no ``key:value`` form.
        :type tags: [str], optional

        :param title: The title of the entry, at most 200 characters. An empty title, or one with leading or trailing whitespace,
            returns ``400``.
        :type title: str, optional
        """
        if applicable_datasource is not unset:
            kwargs["applicable_datasource"] = applicable_datasource
        if expiration_time is not unset:
            kwargs["expiration_time"] = expiration_time
        if tags is not unset:
            kwargs["tags"] = tags
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)

        self_.content = content
        self_.status = status
