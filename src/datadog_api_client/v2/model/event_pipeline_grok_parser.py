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
    from datadog_api_client.v2.model.event_pipeline_grok_parser_rules import EventPipelineGrokParserRules
    from datadog_api_client.v2.model.event_pipeline_grok_parser_type import EventPipelineGrokParserType


class EventPipelineGrokParser(ModelNormal):
    validations = {
        "samples": {
            "max_items": 5,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_grok_parser_rules import EventPipelineGrokParserRules
        from datadog_api_client.v2.model.event_pipeline_grok_parser_type import EventPipelineGrokParserType

        return {
            "grok": (EventPipelineGrokParserRules,),
            "is_enabled": (bool,),
            "name": (str,),
            "samples": ([str],),
            "source": (str,),
            "type": (EventPipelineGrokParserType,),
        }

    attribute_map = {
        "grok": "grok",
        "is_enabled": "is_enabled",
        "name": "name",
        "samples": "samples",
        "source": "source",
        "type": "type",
    }

    def __init__(
        self_,
        grok: EventPipelineGrokParserRules,
        type: EventPipelineGrokParserType,
        is_enabled: Union[bool, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        samples: Union[List[str], UnsetType] = unset,
        **kwargs,
    ):
        """
        Create custom grok rules to parse the full message or a specific attribute of your raw event.

        :param grok: Set of rules for the grok parser.
        :type grok: EventPipelineGrokParserRules

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param name: Name of the processor.
        :type name: str, optional

        :param samples: List of sample events to test this grok parser.
        :type samples: [str], optional

        :param source: Name of the event attribute to parse.
        :type source: str

        :param type: Type of grok parser.
        :type type: EventPipelineGrokParserType
        """
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if name is not unset:
            kwargs["name"] = name
        if samples is not unset:
            kwargs["samples"] = samples
        super().__init__(kwargs)
        source = kwargs.get("source", "message")

        self_.grok = grok
        self_.source = source
        self_.type = type
