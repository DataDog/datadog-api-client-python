# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.security_agent_skill_data import SecurityAgentSkillData
    from datadog_api_client.v2.model.security_agent_skill_list_meta import SecurityAgentSkillListMeta


class SecurityAgentSkillListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_skill_data import SecurityAgentSkillData
        from datadog_api_client.v2.model.security_agent_skill_list_meta import SecurityAgentSkillListMeta

        return {
            "data": ([SecurityAgentSkillData],),
            "meta": (SecurityAgentSkillListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[SecurityAgentSkillData], meta: SecurityAgentSkillListMeta, **kwargs):
        """
        Response containing one page of skills.

        :param data: The skills on this page, newest first. Deleted skills are not listed.
        :type data: [SecurityAgentSkillData]

        :param meta: Metadata of a skill list.
        :type meta: SecurityAgentSkillListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
