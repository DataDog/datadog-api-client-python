# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.csm_threats_agent_event_attributes import CSMThreatsAgentEventAttributes
    from datadog_api_client.v2.model.csm_threats_agent_event_type import CSMThreatsAgentEventType


class CSMThreatsAgentEvent(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.csm_threats_agent_event_attributes import CSMThreatsAgentEventAttributes
        from datadog_api_client.v2.model.csm_threats_agent_event_type import CSMThreatsAgentEventType

        return {
            "attributes": (CSMThreatsAgentEventAttributes,),
            "id": (str,),
            "type": (CSMThreatsAgentEventType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[CSMThreatsAgentEventAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[CSMThreatsAgentEventType, UnsetType] = unset,
        **kwargs,
    ):
        """
        A Workload Protection agent event.

        :param attributes: JSON object containing all event attributes and their associated values.
        :type attributes: CSMThreatsAgentEventAttributes, optional

        :param id: Unique ID of the event.
        :type id: str, optional

        :param type: Type of the event.
        :type type: CSMThreatsAgentEventType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
