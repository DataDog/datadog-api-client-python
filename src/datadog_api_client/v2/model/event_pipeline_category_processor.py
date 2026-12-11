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
    from datadog_api_client.v2.model.event_pipeline_category_processor_category import (
        EventPipelineCategoryProcessorCategory,
    )
    from datadog_api_client.v2.model.event_pipeline_category_processor_type import EventPipelineCategoryProcessorType


class EventPipelineCategoryProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_category_processor_category import (
            EventPipelineCategoryProcessorCategory,
        )
        from datadog_api_client.v2.model.event_pipeline_category_processor_type import (
            EventPipelineCategoryProcessorType,
        )

        return {
            "categories": ([EventPipelineCategoryProcessorCategory],),
            "is_enabled": (bool,),
            "name": (str,),
            "target": (str,),
            "type": (EventPipelineCategoryProcessorType,),
        }

    attribute_map = {
        "categories": "categories",
        "is_enabled": "is_enabled",
        "name": "name",
        "target": "target",
        "type": "type",
    }

    def __init__(
        self_,
        categories: List[EventPipelineCategoryProcessorCategory],
        target: str,
        type: EventPipelineCategoryProcessorType,
        is_enabled: Union[bool, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Use the category processor to add a new attribute (without spaces or special characters
        in the new attribute name) to an event matching a provided search query.
        Use categories to create groups for an analytical view.

        **Notes** :

        * The query can be done on any event attribute or tag, whether it is a facet or not.
          Wildcards can also be used inside your query.
        * Once the event has matched one of the processor queries, it stops.
          Make sure they are properly ordered in case an event could match several queries.
        * The names of the categories must be unique.

        :param categories: Array of categories, each with a filter and the ``name`` value to assign to events that match it.
        :type categories: [EventPipelineCategoryProcessorCategory]

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param name: Name of the processor.
        :type name: str, optional

        :param target: Name of the target attribute whose value is defined by the matching category.
        :type target: str

        :param type: Type of category processor.
        :type type: EventPipelineCategoryProcessorType
        """
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.categories = categories
        self_.target = target
        self_.type = type
