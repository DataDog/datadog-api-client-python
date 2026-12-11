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
    from datadog_api_client.v2.model.event_pipeline_aggregation_key_processor_type import (
        EventPipelineAggregationKeyProcessorType,
    )


class EventPipelineAggregationKeyProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_aggregation_key_processor_type import (
            EventPipelineAggregationKeyProcessorType,
        )

        return {
            "is_enabled": (bool,),
            "name": (str,),
            "overwrite_existing": (bool,),
            "sources": ([str],),
            "type": (EventPipelineAggregationKeyProcessorType,),
        }

    attribute_map = {
        "is_enabled": "is_enabled",
        "name": "name",
        "overwrite_existing": "overwrite_existing",
        "sources": "sources",
        "type": "type",
    }

    def __init__(
        self_,
        sources: List[str],
        type: EventPipelineAggregationKeyProcessorType,
        is_enabled: Union[bool, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        overwrite_existing: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Use the aggregation key processor to set the aggregation key of an event, which groups related events
        together, from the values of up to five event attributes or tags.

        **Notes** :

        * The values of the sources are sorted, joined and hashed, so the order of the sources does not matter.
        * When none of the sources has a value, the event is left unchanged.
        * The event's source is added to the key unless ``@evt.source_id`` is one of the sources.
        * Alert events are skipped.

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param name: Name of the processor.
        :type name: str, optional

        :param overwrite_existing: If ``true`` , replaces an aggregation key the event already has.
            If ``false`` , leaves events that already have an aggregation key unchanged.
        :type overwrite_existing: bool, optional

        :param sources: Event attributes and tags whose values are hashed into the aggregation key.
            Prefix a value with ``@`` to use an event attribute (for example ``@check.name`` );
            any other value is a tag key (for example ``host`` ). Between 1 and 5 sources are accepted.
        :type sources: [str]

        :param type: Type of aggregation key processor.
        :type type: EventPipelineAggregationKeyProcessorType
        """
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if name is not unset:
            kwargs["name"] = name
        if overwrite_existing is not unset:
            kwargs["overwrite_existing"] = overwrite_existing
        super().__init__(kwargs)

        self_.sources = sources
        self_.type = type
