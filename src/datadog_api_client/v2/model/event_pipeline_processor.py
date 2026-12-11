# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class EventPipelineProcessor(ModelComposed):
    def __init__(self, **kwargs):
        """
        Definition of an event processor. The ``type`` property identifies the processor.
        The two lookup processor variants share the ``lookup-processor`` type and differ by
        their required ``lookup_table`` or ``lookup_enrichment_table`` property.

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param name: Name of the processor.
        :type name: str, optional

        :param overwrite_existing: If `true`, replaces an aggregation key the event already has.
            If `false`, leaves events that already have an aggregation key unchanged.
        :type overwrite_existing: bool, optional

        :param sources: Event attributes and tags whose values are hashed into the aggregation key.
            Prefix a value with `@` to use an event attribute (for example `@check.name`);
            any other value is a tag key (for example `host`). Between 1 and 5 sources are accepted.
        :type sources: [str]

        :param type: Type of aggregation key processor.
        :type type: EventPipelineAggregationKeyProcessorType

        :param expression: Arithmetic operation between one or more event attributes.
        :type expression: str

        :param is_replace_missing: If `true`, replaces all missing attributes in `expression` with `0`. If `false`,
            skips the operation when an attribute is missing.
        :type is_replace_missing: bool, optional

        :param target: Name of the attribute that contains the result of the arithmetic operation.
        :type target: str

        :param override_on_conflict: Whether to override the target element if it's already set.
        :type override_on_conflict: bool, optional

        :param preserve_source: Remove or preserve the remapped source element.
        :type preserve_source: bool, optional

        :param source_type: Defines if the sources are from event `attribute` or `tag`.
        :type source_type: str, optional

        :param target_format: If the `target_type` of the remapper is `attribute`, try to cast the value to a new specific type.
            If the cast is not possible, the original type is kept. `string`, `integer`, or `double` are the possible types.
            If the `target_type` is `tag`, this parameter may not be specified.
        :type target_format: EventPipelineAttributeRemapperTargetFormat, optional

        :param target_type: Defines if the final attribute or tag name is from event `attribute` or `tag`.
        :type target_type: str, optional

        :param categories: Array of categories, each with a filter and the `name` value to assign to events that match it.
        :type categories: [EventPipelineCategoryProcessorCategory]

        :param grok: Set of rules for the grok parser.
        :type grok: EventPipelineGrokParserRules

        :param samples: List of sample events to test this grok parser.
        :type samples: [str], optional

        :param source: Name of the event attribute to parse.
        :type source: str

        :param default_lookup: Value to set the target attribute if the source value is not found in the list.
        :type default_lookup: str, optional

        :param lookup_table: Mapping table of values for the source attribute and their associated target attribute values,
            formatted as `["source_key1,target_value1", "source_key2,target_value2"]`.
        :type lookup_table: [str]

        :param lookup_enrichment_table: Name of the Reference Table for the source attribute and their associated
            target attribute values.
        :type lookup_enrichment_table: str

        :param template: A formula with one or more attributes and raw text. At most 256 characters.
        :type template: str

        :param script: The Vector Remap Language (VRL) program to run against each matching event.
            The script must contain at least one non-blank character and can be at most 9,997 bytes when UTF-8 encoded.
        :type script: str
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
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
        from datadog_api_client.v2.model.event_pipeline_string_builder_processor import (
            EventPipelineStringBuilderProcessor,
        )
        from datadog_api_client.v2.model.event_pipeline_vrl_processor import EventPipelineVrlProcessor

        return {
            "oneOf": [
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
            ],
        }
