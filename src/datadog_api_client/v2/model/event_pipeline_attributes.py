# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.event_pipeline_filter import EventPipelineFilter
    from datadog_api_client.v2.model.event_pipeline_processor import EventPipelineProcessor
    from datadog_api_client.v2.model.event_pipeline_aggregation_key_processor import (
        EventPipelineAggregationKeyProcessor,
    )
    from datadog_api_client.v2.model.event_pipeline_arithmetic_processor import EventPipelineArithmeticProcessor
    from datadog_api_client.v2.model.event_pipeline_attribute_remapper import EventPipelineAttributeRemapper
    from datadog_api_client.v2.model.event_pipeline_category_processor import EventPipelineCategoryProcessor
    from datadog_api_client.v2.model.event_pipeline_date_remapper import EventPipelineDateRemapper
    from datadog_api_client.v2.model.event_pipeline_grok_parser import EventPipelineGrokParser
    from datadog_api_client.v2.model.event_pipeline_lookup_processor import EventPipelineLookupProcessor
    from datadog_api_client.v2.model.event_pipeline_reference_table_lookup_processor import (
        EventPipelineReferenceTableLookupProcessor,
    )
    from datadog_api_client.v2.model.event_pipeline_service_remapper import EventPipelineServiceRemapper
    from datadog_api_client.v2.model.event_pipeline_status_remapper import EventPipelineStatusRemapper
    from datadog_api_client.v2.model.event_pipeline_string_builder_processor import EventPipelineStringBuilderProcessor
    from datadog_api_client.v2.model.event_pipeline_vrl_processor import EventPipelineVrlProcessor


class EventPipelineAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_filter import EventPipelineFilter
        from datadog_api_client.v2.model.event_pipeline_processor import EventPipelineProcessor

        return {
            "description": (str,),
            "filter": (EventPipelineFilter,),
            "is_enabled": (bool,),
            "is_read_only": (bool,),
            "name": (str,),
            "processors": ([EventPipelineProcessor],),
            "tags": ([str],),
        }

    attribute_map = {
        "description": "description",
        "filter": "filter",
        "is_enabled": "is_enabled",
        "is_read_only": "is_read_only",
        "name": "name",
        "processors": "processors",
        "tags": "tags",
    }

    def __init__(
        self_,
        description: str,
        filter: EventPipelineFilter,
        is_enabled: bool,
        is_read_only: bool,
        name: str,
        processors: List[
            Union[
                EventPipelineProcessor,
                EventPipelineAggregationKeyProcessor,
                EventPipelineArithmeticProcessor,
                EventPipelineAttributeRemapper,
                EventPipelineCategoryProcessor,
                EventPipelineDateRemapper,
                EventPipelineGrokParser,
                EventPipelineLookupProcessor,
                EventPipelineReferenceTableLookupProcessor,
                EventPipelineServiceRemapper,
                EventPipelineStatusRemapper,
                EventPipelineStringBuilderProcessor,
                EventPipelineVrlProcessor,
            ]
        ],
        tags: List[str],
        **kwargs,
    ):
        """
        Attributes of an event pipeline.

        :param description: A description of the pipeline.
        :type description: str

        :param filter: Filter that selects the events a pipeline or category applies to.
        :type filter: EventPipelineFilter

        :param is_enabled: Whether or not the pipeline is enabled.
        :type is_enabled: bool

        :param is_read_only: Whether the pipeline is a read-only integration pipeline managed by Datadog.
            Read-only pipelines can be reordered, but updating or deleting them returns 403.
        :type is_read_only: bool

        :param name: Name of the pipeline.
        :type name: str

        :param processors: Ordered list of processors in this pipeline. Processors run in the order listed.
        :type processors: [EventPipelineProcessor]

        :param tags: A list of tags associated with the pipeline.
        :type tags: [str]
        """
        super().__init__(kwargs)

        self_.description = description
        self_.filter = filter
        self_.is_enabled = is_enabled
        self_.is_read_only = is_read_only
        self_.name = name
        self_.processors = processors
        self_.tags = tags
