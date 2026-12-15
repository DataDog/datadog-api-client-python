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
    from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_raw_schema_data import (
        EntityResponseDataRelationshipsRawSchemaData,
    )


class EntityResponseDataRelationshipsRawSchema(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_software_catalog.v2.model.entity_response_data_relationships_raw_schema_data import (
            EntityResponseDataRelationshipsRawSchemaData,
        )

        return {
            "data": (EntityResponseDataRelationshipsRawSchemaData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: EntityResponseDataRelationshipsRawSchemaData, **kwargs):
        """
        Raw schema relationship linking an entity to its raw schema resource.

        :param data: Raw schema relationship data containing the raw schema resource identifier and type.
        :type data: EntityResponseDataRelationshipsRawSchemaData
        """
        super().__init__(kwargs)

        self_.data = data
