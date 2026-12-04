# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_reference_tables.v2.model.patch_table_request_data_attributes_schema_fields_items import (
        PatchTableRequestDataAttributesSchemaFieldsItems,
    )


class PatchTableRequestDataAttributesSchema(ModelNormal):
    validations = {
        "fields": {
            "max_items": 200,
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_reference_tables.v2.model.patch_table_request_data_attributes_schema_fields_items import (
            PatchTableRequestDataAttributesSchemaFieldsItems,
        )

        return {
            "fields": ([PatchTableRequestDataAttributesSchemaFieldsItems],),
            "primary_keys": ([str],),
        }

    attribute_map = {
        "fields": "fields",
        "primary_keys": "primary_keys",
    }

    def __init__(
        self_, fields: List[PatchTableRequestDataAttributesSchemaFieldsItems], primary_keys: List[str], **kwargs
    ):
        """
        Schema defining the updates to the structure and columns of the reference table. Schema fields cannot be deleted or renamed.

        :param fields: The schema fields. Maximum of 200 columns.
        :type fields: [PatchTableRequestDataAttributesSchemaFieldsItems]

        :param primary_keys: List of field names that serve as primary keys for the table. Only one primary key is supported, and it is used as an ID to retrieve rows. Primary keys cannot be changed after table creation.
        :type primary_keys: [str]
        """
        super().__init__(kwargs)

        self_.fields = fields
        self_.primary_keys = primary_keys
