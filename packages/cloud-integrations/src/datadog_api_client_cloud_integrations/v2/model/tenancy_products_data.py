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
    from datadog_api_client_cloud_integrations.v2.model.tenancy_products_data_attributes import (
        TenancyProductsDataAttributes,
    )
    from datadog_api_client_cloud_integrations.v2.model.tenancy_products_data_type import TenancyProductsDataType


class TenancyProductsData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.tenancy_products_data_attributes import (
            TenancyProductsDataAttributes,
        )
        from datadog_api_client_cloud_integrations.v2.model.tenancy_products_data_type import TenancyProductsDataType

        return {
            "attributes": (TenancyProductsDataAttributes,),
            "id": (str,),
            "type": (TenancyProductsDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: TenancyProductsDataType,
        attributes: Union[TenancyProductsDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A single OCI tenancy product resource object containing the tenancy ID, type, and product attributes.

        :param attributes: Attributes of an OCI tenancy product resource, containing the list of available products and their enablement status.
        :type attributes: TenancyProductsDataAttributes, optional

        :param id: The OCID of the OCI tenancy.
        :type id: str, optional

        :param type: OCI tenancy product resource type.
        :type type: TenancyProductsDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
