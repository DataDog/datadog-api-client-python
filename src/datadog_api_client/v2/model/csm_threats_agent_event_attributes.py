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
    from datadog_api_client.v2.model.csm_threats_agent_event_custom_attributes import (
        CSMThreatsAgentEventCustomAttributes,
    )


class CSMThreatsAgentEventAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.csm_threats_agent_event_custom_attributes import (
            CSMThreatsAgentEventCustomAttributes,
        )

        return {
            "attributes": (CSMThreatsAgentEventCustomAttributes,),
            "service": (str,),
            "tags": ([str],),
            "timestamp": (datetime,),
        }

    attribute_map = {
        "attributes": "attributes",
        "service": "service",
        "tags": "tags",
        "timestamp": "timestamp",
    }

    def __init__(
        self_,
        attributes: Union[CSMThreatsAgentEventCustomAttributes, UnsetType] = unset,
        service: Union[str, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        timestamp: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        JSON object containing all event attributes and their associated values.

        :param attributes: JSON object of the agent event attributes, such as ``evt`` , ``process`` , and ``agent``.
            Attributes are nested by path: the facet ``@evt.name`` used in queries is returned as ``attributes.evt.name``.
        :type attributes: CSMThreatsAgentEventCustomAttributes, optional

        :param service: Name of the service that generated the event.
        :type service: str, optional

        :param tags: Array of tags associated with the event.
        :type tags: [str], optional

        :param timestamp: Timestamp of the event.
        :type timestamp: datetime, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if service is not unset:
            kwargs["service"] = service
        if tags is not unset:
            kwargs["tags"] = tags
        if timestamp is not unset:
            kwargs["timestamp"] = timestamp
        super().__init__(kwargs)
