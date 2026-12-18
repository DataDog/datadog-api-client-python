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
    from datadog_api_client.v2.model.csm_threats_agent_event import CSMThreatsAgentEvent
    from datadog_api_client.v2.model.csm_threats_agent_events_response_metadata import (
        CSMThreatsAgentEventsResponseMetadata,
    )


class CSMThreatsAgentEventsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.csm_threats_agent_event import CSMThreatsAgentEvent
        from datadog_api_client.v2.model.csm_threats_agent_events_response_metadata import (
            CSMThreatsAgentEventsResponseMetadata,
        )

        return {
            "data": ([CSMThreatsAgentEvent],),
            "meta": (CSMThreatsAgentEventsResponseMetadata,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: Union[List[CSMThreatsAgentEvent], UnsetType] = unset,
        meta: Union[CSMThreatsAgentEventsResponseMetadata, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response object with all agent events matching the request and pagination information.

        :param data: Array of agent events matching the request.
        :type data: [CSMThreatsAgentEvent], optional

        :param meta: The metadata associated with a request.
        :type meta: CSMThreatsAgentEventsResponseMetadata, optional
        """
        if data is not unset:
            kwargs["data"] = data
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)
