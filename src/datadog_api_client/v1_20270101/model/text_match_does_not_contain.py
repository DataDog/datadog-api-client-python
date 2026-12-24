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
    from datadog_api_client.v1_20270101.model.text_match_does_not_contain_type import TextMatchDoesNotContainType


class TextMatchDoesNotContain(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.text_match_does_not_contain_type import TextMatchDoesNotContainType

        return {
            "type": (TextMatchDoesNotContainType,),
            "value": (str,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(self_, type: TextMatchDoesNotContainType, value: str, **kwargs):
        """
        Text Match Does Not Contain.

        :param type: Type discriminator.
        :type type: TextMatchDoesNotContainType

        :param value: Value.
        :type value: str
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
