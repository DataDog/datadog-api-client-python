# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.event_pipeline_order_attributes import EventPipelineOrderAttributes
    from datadog_api_client.v2.model.event_pipeline_order_type import EventPipelineOrderType


class EventPipelineOrderData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_order_attributes import EventPipelineOrderAttributes
        from datadog_api_client.v2.model.event_pipeline_order_type import EventPipelineOrderType

        return {
            "attributes": (EventPipelineOrderAttributes,),
            "id": (str,),
            "type": (EventPipelineOrderType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: EventPipelineOrderAttributes, id: str, type: EventPipelineOrderType, **kwargs):
        """
        The event pipeline order of the organization.

        :param attributes: Attributes of the event pipeline order.
        :type attributes: EventPipelineOrderAttributes

        :param id: The ID of the event pipeline order. There is one order per organization,
            so the value is always ``pipeline_order``.
        :type id: str

        :param type: The type of the resource. The value should always be ``event_pipeline_order``.
        :type type: EventPipelineOrderType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
