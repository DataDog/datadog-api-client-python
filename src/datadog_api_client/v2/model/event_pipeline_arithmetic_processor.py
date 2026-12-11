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
    from datadog_api_client.v2.model.event_pipeline_arithmetic_processor_type import (
        EventPipelineArithmeticProcessorType,
    )


class EventPipelineArithmeticProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.event_pipeline_arithmetic_processor_type import (
            EventPipelineArithmeticProcessorType,
        )

        return {
            "expression": (str,),
            "is_enabled": (bool,),
            "is_replace_missing": (bool,),
            "name": (str,),
            "target": (str,),
            "type": (EventPipelineArithmeticProcessorType,),
        }

    attribute_map = {
        "expression": "expression",
        "is_enabled": "is_enabled",
        "is_replace_missing": "is_replace_missing",
        "name": "name",
        "target": "target",
        "type": "type",
    }

    def __init__(
        self_,
        expression: str,
        target: str,
        type: EventPipelineArithmeticProcessorType,
        is_enabled: Union[bool, UnsetType] = unset,
        is_replace_missing: Union[bool, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Use the arithmetic processor to add a new attribute (without spaces or special characters
        in the new attribute name) to an event with the result of the provided formula.
        This enables you to remap different time attributes with different units into a single attribute,
        or to compute operations on attributes within the same event.

        The formula can use parentheses and the basic arithmetic operators ``-`` , ``+`` , ``*`` , ``/``.

        By default, the calculation is skipped if an attribute is missing.
        Set ``is_replace_missing`` to ``true`` to replace missing attribute values with 0.
        An attribute is missing if it is not found in the event attributes,
        or if it cannot be converted to a number.

        **Notes** :

        * The operator ``-`` needs to be space split in the formula as it can also be contained in attribute names.
        * If the target attribute already exists, it is overwritten by the result of the formula.
        * Results are rounded up to the 9th decimal.

        :param expression: Arithmetic operation between one or more event attributes.
        :type expression: str

        :param is_enabled: Whether or not the processor is enabled.
        :type is_enabled: bool, optional

        :param is_replace_missing: If ``true`` , replaces all missing attributes in ``expression`` with ``0``. If ``false`` ,
            skips the operation when an attribute is missing.
        :type is_replace_missing: bool, optional

        :param name: Name of the processor.
        :type name: str, optional

        :param target: Name of the attribute that contains the result of the arithmetic operation.
        :type target: str

        :param type: Type of arithmetic processor.
        :type type: EventPipelineArithmeticProcessorType
        """
        if is_enabled is not unset:
            kwargs["is_enabled"] = is_enabled
        if is_replace_missing is not unset:
            kwargs["is_replace_missing"] = is_replace_missing
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.expression = expression
        self_.target = target
        self_.type = type
