# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.text_match_contains_type import TextMatchContainsType


class TextMatchContains(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.text_match_contains_type import TextMatchContainsType

        return {
            "type": (TextMatchContainsType,),
            "value": (str,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(self_, type: TextMatchContainsType, value: str, **kwargs):
        """
        Text Match Contains.

        :param type: Type discriminator.
        :type type: TextMatchContainsType

        :param value: Value.
        :type value: str
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
