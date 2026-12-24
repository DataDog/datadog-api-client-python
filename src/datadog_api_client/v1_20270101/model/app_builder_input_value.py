# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.app_builder_input_value_value import AppBuilderInputValueValue


class AppBuilderInputValue(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.app_builder_input_value_value import AppBuilderInputValueValue

        return {
            "name": (str,),
            "value": (AppBuilderInputValueValue,),
        }

    attribute_map = {
        "name": "name",
        "value": "value",
    }

    def __init__(self_, name: str, value: Union[AppBuilderInputValueValue, str, float, bool], **kwargs):
        """
        App Builder Input Value.

        :param name: Name.
        :type name: str

        :param value: Static value passed to the App Builder input (string, number, or boolean).
        :type value: AppBuilderInputValueValue
        """
        super().__init__(kwargs)

        self_.name = name
        self_.value = value
