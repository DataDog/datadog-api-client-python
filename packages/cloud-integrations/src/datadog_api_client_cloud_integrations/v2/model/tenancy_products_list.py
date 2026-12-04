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
    from datadog_api_client_cloud_integrations.v2.model.tenancy_products_data import TenancyProductsData


class TenancyProductsList(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.tenancy_products_data import TenancyProductsData

        return {
            "data": ([TenancyProductsData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[TenancyProductsData], **kwargs):
        """
        Response containing a list of OCI tenancy product resources with their product enablement status.

        :param data: List of OCI tenancy product resource objects.
        :type data: [TenancyProductsData]
        """
        super().__init__(kwargs)

        self_.data = data
