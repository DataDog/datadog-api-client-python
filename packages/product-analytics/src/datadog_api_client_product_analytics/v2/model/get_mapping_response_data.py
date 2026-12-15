# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_product_analytics.v2.model.get_mapping_response_data_attributes import (
        GetMappingResponseDataAttributes,
    )
    from datadog_api_client_product_analytics.v2.model.get_mapping_response_data_type import GetMappingResponseDataType


class GetMappingResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.get_mapping_response_data_attributes import (
            GetMappingResponseDataAttributes,
        )
        from datadog_api_client_product_analytics.v2.model.get_mapping_response_data_type import (
            GetMappingResponseDataType,
        )

        return {
            "attributes": (GetMappingResponseDataAttributes,),
            "id": (str,),
            "type": (GetMappingResponseDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: GetMappingResponseDataType,
        attributes: Union[GetMappingResponseDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object containing the resource type and attributes for the get mapping response.

        :param attributes: Attributes of the get mapping response, containing the list of configured entity attributes.
        :type attributes: GetMappingResponseDataAttributes, optional

        :param id: Unique identifier for the get mapping response resource.
        :type id: str, optional

        :param type: Get mappings response resource type.
        :type type: GetMappingResponseDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
