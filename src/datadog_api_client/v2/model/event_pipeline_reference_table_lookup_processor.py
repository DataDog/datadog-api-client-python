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
    from datadog_api_client.v2.model.event_pipeline_lookup_processor_type import EventPipelineLookupProcessorType


class EventPipelineReferenceTableLookupProcessor(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_lookup_processor_type import EventPipelineLookupProcessorType

        return {
            "is_enabled": (bool,),
            "lookup_enrichment_table": (str,),
            "name": (str,),
            "source": (str,),
            "target": (str,),
            "type": (EventPipelineLookupProcessorType,),
        }

    attribute_map = {
        "is_enabled": "is_enabled",
        "lookup_enrichment_table": "lookup_enrichment_table",
        "name": "name",
        "source": "source",
        "target": "target",
        "type": "type",
    }

    def __init__(
        self_,
        lookup_enrichment_table: str,
        source: str,
        target: str,
        type: EventPipelineLookupProcessorType,
        is_enabled: Union[bool, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Use the lookup processor to define a mapping between an event attribute
        and a human readable value saved in a Reference Table.
        For example, you can use the lookup processor to map an internal service ID
        into a human readable service name.

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param lookup_enrichment_table: Name of the Reference Table for the source attribute and their associated
            target attribute values.
        :type lookup_enrichment_table: str

        :param name: Name of the processor.
        :type name: str, optional

        :param source: Source attribute used to perform the lookup.
        :type source: str

        :param target: Name of the attribute that contains the corresponding value in the mapping list.
        :type target: str

        :param type: Type of lookup processor.
        :type type: EventPipelineLookupProcessorType
        """
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.lookup_enrichment_table = lookup_enrichment_table
        self_.source = source
        self_.target = target
        self_.type = type
