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
    from datadog_api_client_cloud_integrations.v2.model.tenancy_config_data import TenancyConfigData


class TenancyConfig(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.tenancy_config_data import TenancyConfigData

        return {
            "data": (TenancyConfigData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[TenancyConfigData, UnsetType] = unset, **kwargs):
        """
        Response containing a single OCI tenancy integration configuration.

        :param data: A single OCI tenancy integration configuration resource object containing the tenancy ID, type, and configuration attributes.
        :type data: TenancyConfigData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
