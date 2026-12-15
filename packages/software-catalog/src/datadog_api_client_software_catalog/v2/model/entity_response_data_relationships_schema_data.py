# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_schema_data_type import (
        EntityResponseDataRelationshipsSchemaDataType,
    )


class EntityResponseDataRelationshipsSchemaData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_schema_data_type import (
            EntityResponseDataRelationshipsSchemaDataType,
        )

        return {
            "id": (str,),
            "type": (EntityResponseDataRelationshipsSchemaDataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: EntityResponseDataRelationshipsSchemaDataType, **kwargs):
        """
        Schema relationship data containing the schema resource identifier and type.

        :param id: Entity schema unique identifier.
        :type id: str

        :param type: Schema resource type.
        :type type: EntityResponseDataRelationshipsSchemaDataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
