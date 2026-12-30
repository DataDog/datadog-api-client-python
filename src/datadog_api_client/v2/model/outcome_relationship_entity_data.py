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
    from datadog_api_client.v2.model.entity_response_data_type import EntityResponseDataType


class OutcomeRelationshipEntityData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.entity_response_data_type import EntityResponseDataType

        return {
            "id": (str,),
            "type": (EntityResponseDataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: EntityResponseDataType, **kwargs):
        """
        A reference to an entity.

        :param id: The entity reference, such as ``service:my-service``.
        :type id: str

        :param type: Entity resource type.
        :type type: EntityResponseDataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
