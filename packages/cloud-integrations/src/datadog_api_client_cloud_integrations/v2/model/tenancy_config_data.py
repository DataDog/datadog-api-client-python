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
    from datadog_api_client_cloud_integrations.v2.model.tenancy_config_data_attributes import (
        TenancyConfigDataAttributes,
    )
    from datadog_api_client_cloud_integrations.v2.model.update_tenancy_config_data_type import (
        UpdateTenancyConfigDataType,
    )


class TenancyConfigData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.tenancy_config_data_attributes import (
            TenancyConfigDataAttributes,
        )
        from datadog_api_client_cloud_integrations.v2.model.update_tenancy_config_data_type import (
            UpdateTenancyConfigDataType,
        )

        return {
            "attributes": (TenancyConfigDataAttributes,),
            "id": (str,),
            "type": (UpdateTenancyConfigDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: UpdateTenancyConfigDataType,
        attributes: Union[TenancyConfigDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A single OCI tenancy integration configuration resource object containing the tenancy ID, type, and configuration attributes.

        :param attributes: Attributes of an OCI tenancy integration configuration, including authentication details, region settings, and collection options.
        :type attributes: TenancyConfigDataAttributes, optional

        :param id: The OCID of the OCI tenancy.
        :type id: str, optional

        :param type: OCI tenancy resource type.
        :type type: UpdateTenancyConfigDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
