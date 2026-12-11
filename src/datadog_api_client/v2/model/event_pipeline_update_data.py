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
    from datadog_api_client.v2.model.event_pipeline_update_attributes import EventPipelineUpdateAttributes
    from datadog_api_client.v2.model.event_pipeline_type import EventPipelineType


class EventPipelineUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_update_attributes import EventPipelineUpdateAttributes
        from datadog_api_client.v2.model.event_pipeline_type import EventPipelineType

        return {
            "attributes": (EventPipelineUpdateAttributes,),
            "id": (str,),
            "type": (EventPipelineType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: EventPipelineUpdateAttributes, id: str, type: EventPipelineType, **kwargs):
        """
        The event pipeline to update.

        :param attributes: Attributes of the event pipeline. The update replaces the whole pipeline:
            any omitted optional attribute is reset, and omitting ``processors`` removes every processor.
        :type attributes: EventPipelineUpdateAttributes

        :param id: The ID of the event pipeline. Must match the ``pipeline_id`` path parameter.
        :type id: str

        :param type: The type of the resource. The value should always be ``event_pipeline``.
        :type type: EventPipelineType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
