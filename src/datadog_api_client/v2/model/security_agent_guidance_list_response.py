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
    from datadog_api_client.v2.model.security_agent_guidance_data import SecurityAgentGuidanceData
    from datadog_api_client.v2.model.security_agent_guidance_list_meta import SecurityAgentGuidanceListMeta


class SecurityAgentGuidanceListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.security_agent_guidance_data import SecurityAgentGuidanceData
        from datadog_api_client.v2.model.security_agent_guidance_list_meta import SecurityAgentGuidanceListMeta

        return {
            "data": ([SecurityAgentGuidanceData],),
            "meta": (SecurityAgentGuidanceListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[SecurityAgentGuidanceData], meta: SecurityAgentGuidanceListMeta, **kwargs):
        """
        Paginated list of guidance entries.

        :param data: Guidance entries for the requested page.
        :type data: [SecurityAgentGuidanceData]

        :param meta: Response metadata for listing guidance entries.
        :type meta: SecurityAgentGuidanceListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
