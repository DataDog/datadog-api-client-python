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
    from datadog_api_client.v2.model.muted_indicator_attributes import MutedIndicatorAttributes
    from datadog_api_client.v2.model.muted_indicator_type import MutedIndicatorType


class MutedIndicatorData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.muted_indicator_attributes import MutedIndicatorAttributes
        from datadog_api_client.v2.model.muted_indicator_type import MutedIndicatorType

        return {
            "attributes": (MutedIndicatorAttributes,),
            "id": (str,),
            "type": (MutedIndicatorType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: MutedIndicatorAttributes, id: str, type: MutedIndicatorType, **kwargs):
        """
        A muted indicator.

        :param attributes: Attributes of a muted indicator.
        :type attributes: MutedIndicatorAttributes

        :param id: Identifier of the muted indicator, formatted as ``<indicator_type>:<indicator>``.
        :type id: str

        :param type: Muted indicator resource type.
        :type type: MutedIndicatorType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
