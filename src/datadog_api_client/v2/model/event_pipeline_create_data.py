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
    from datadog_api_client.v2.model.event_pipeline_create_attributes import EventPipelineCreateAttributes
    from datadog_api_client.v2.model.event_pipeline_type import EventPipelineType


class EventPipelineCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_create_attributes import EventPipelineCreateAttributes
        from datadog_api_client.v2.model.event_pipeline_type import EventPipelineType

        return {
            "attributes": (EventPipelineCreateAttributes,),
            "type": (EventPipelineType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: EventPipelineCreateAttributes, type: EventPipelineType, **kwargs):
        """
        The event pipeline to create.

        :param attributes: Attributes of the event pipeline to create.
        :type attributes: EventPipelineCreateAttributes

        :param type: The type of the resource. The value should always be ``event_pipeline``.
        :type type: EventPipelineType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
