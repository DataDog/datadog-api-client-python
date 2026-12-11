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
    from datadog_api_client.v2.model.event_pipeline_data import EventPipelineData


class EventPipelinesListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_data import EventPipelineData

        return {
            "data": ([EventPipelineData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[EventPipelineData], **kwargs):
        """
        Response containing every event pipeline of the organization.

        :param data: The event pipelines of the organization, in processing order.
        :type data: [EventPipelineData]
        """
        super().__init__(kwargs)

        self_.data = data
