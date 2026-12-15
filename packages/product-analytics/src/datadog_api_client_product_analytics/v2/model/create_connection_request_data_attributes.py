# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_product_analytics.v2.model.list_connections_response_data_attributes_connections_items_details import (
        ListConnectionsResponseDataAttributesConnectionsItemsDetails,
    )
    from datadog_api_client_product_analytics.v2.model.create_connection_request_data_attributes_fields_items import (
        CreateConnectionRequestDataAttributesFieldsItems,
    )


class CreateConnectionRequestDataAttributes(ModelNormal):
    validations = {
        "name": {
            "max_length": 255,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.list_connections_response_data_attributes_connections_items_details import (
            ListConnectionsResponseDataAttributesConnectionsItemsDetails,
        )
        from datadog_api_client_product_analytics.v2.model.create_connection_request_data_attributes_fields_items import (
            CreateConnectionRequestDataAttributesFieldsItems,
        )

        return {
            "details": (ListConnectionsResponseDataAttributesConnectionsItemsDetails,),
            "fields": ([CreateConnectionRequestDataAttributesFieldsItems],),
            "join_attribute": (str,),
            "join_type": (str,),
            "metadata": ({str: (str,)},),
            "name": (str,),
            "type": (str,),
        }

    attribute_map = {
        "details": "details",
        "fields": "fields",
        "join_attribute": "join_attribute",
        "join_type": "join_type",
        "metadata": "metadata",
        "name": "name",
        "type": "type",
    }

    def __init__(
        self_,
        join_attribute: str,
        join_type: str,
        type: str,
        details: Union[ListConnectionsResponseDataAttributesConnectionsItemsDetails, UnsetType] = unset,
        fields: Union[List[CreateConnectionRequestDataAttributesFieldsItems], UnsetType] = unset,
        metadata: Union[Dict[str, str], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes defining the data source connection, including join configuration and custom fields.

        :param details: Type-specific configuration of the connection. Only the field matching the connection type is set.
        :type details: ListConnectionsResponseDataAttributesConnectionsItemsDetails, optional

        :param fields: List of custom attribute fields to import from the data source.
        :type fields: [CreateConnectionRequestDataAttributesFieldsItems], optional

        :param join_attribute: The attribute in the data source used to join records with the entity.
        :type join_attribute: str

        :param join_type: The type of join key used to link the data source to the entity (for example, email or user_id).
        :type join_type: str

        :param metadata: Additional key-value metadata associated with the connection.
        :type metadata: {str: (str,)}, optional

        :param name: Display name of the connection.
        :type name: str, optional

        :param type: The type of data source connection (for example, ref_table).
        :type type: str
        """
        if details is not unset:
            kwargs["details"] = details
        if fields is not unset:
            kwargs["fields"] = fields
        if metadata is not unset:
            kwargs["metadata"] = metadata
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)

        self_.join_attribute = join_attribute
        self_.join_type = join_type
        self_.type = type
