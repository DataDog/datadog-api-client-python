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


class EventPipelineUpdateAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 35000,
        },
        "name": {
            "max_length": 150,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_filter import EventPipelineFilter
        from datadog_api_client.v2.model.event_pipeline_processor import EventPipelineProcessor

        return {
            "description": (str,),
            "filter": (EventPipelineFilter,),
            "is_enabled": (bool,),
            "name": (str,),
            "processors": ([EventPipelineProcessor],),
            "tags": ([str],),
        }

    attribute_map = {
        "description": "description",
        "filter": "filter",
        "is_enabled": "is_enabled",
        "name": "name",
        "processors": "processors",
        "tags": "tags",
    }

    def __init__(
        self_,
        name: str,
        description: Union[str, UnsetType] = unset,
        filter: Union[EventPipelineFilter, UnsetType] = unset,
        is_enabled: Union[bool, UnsetType] = unset,
        processors: Union[
            List[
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
            UnsetType,
        ] = unset,
        tags: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of the event pipeline. The update replaces the whole pipeline:
        any omitted optional attribute is reset, and omitting ``processors`` removes every processor.

        :param description: A description of the pipeline. At most 35,000 characters.
        :type description: str, optional

        :param filter: Filter that selects the events a pipeline or category applies to.
        :type filter: EventPipelineFilter, optional

        :param is_enabled: Whether or not the pipeline is enabled.
        :type is_enabled: bool, optional

        :param name: Name of the pipeline. At most 150 characters.
        :type name: str

        :param processors: Ordered list of processors in this pipeline. Processors run in the order listed.
        :type processors: [EventPipelineProcessor], optional

        :param tags: A list of tags associated with the pipeline.
        :type tags: [str], optional
        """
        if description is not unset:
            kwargs["description"] = description
        if filter is not unset:
            kwargs["filter"] = filter
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if processors is not unset:
            kwargs["processors"] = processors
        if tags is not unset:
            kwargs["tags"] = tags
        super().__init__(kwargs)

        self_.name = name
