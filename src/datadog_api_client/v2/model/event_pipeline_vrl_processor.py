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
    from datadog_api_client.v2.model.event_pipeline_vrl_processor_type import EventPipelineVrlProcessorType


class EventPipelineVrlProcessor(ModelNormal):
    validations = {
        "script": {
            "max_length": 9997,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_vrl_processor_type import EventPipelineVrlProcessorType

        return {
            "is_enabled": (bool,),
            "name": (str,),
            "script": (str,),
            "type": (EventPipelineVrlProcessorType,),
        }

    attribute_map = {
        "is_enabled": "is_enabled",
        "name": "name",
        "script": "script",
        "type": "type",
    }

    def __init__(
        self_,
        script: str,
        type: EventPipelineVrlProcessorType,
        is_enabled: Union[bool, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Use the VRL processor to transform events with a `Vector Remap Language (VRL) <https://vector.dev/docs/reference/vrl/>`_ program.
        The script runs against each event that matches the pipeline filter and can read, add,
        modify, or remove event attributes.

        **Notes** :

        * The VRL processor is available only to organizations that have it enabled.
          Other organizations receive a ``400`` response when they send a pipeline that contains it.
        * The script is compiled when the pipeline is saved. The API returns a ``400`` response if the script
          does not compile, or if it writes to or deletes reserved event fields.

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param name: Name of the processor.
        :type name: str, optional

        :param script: The Vector Remap Language (VRL) program to run against each matching event.
            The script must contain at least one non-blank character and can be at most 9,997 bytes when UTF-8 encoded.
        :type script: str

        :param type: Type of VRL processor.
        :type type: EventPipelineVrlProcessorType
        """
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.script = script
        self_.type = type
