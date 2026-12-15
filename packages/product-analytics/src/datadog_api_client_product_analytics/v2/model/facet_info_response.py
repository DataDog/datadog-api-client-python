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
    from datadog_api_client_product_analytics.v2.model.facet_info_response_data import FacetInfoResponseData


class FacetInfoResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.facet_info_response_data import FacetInfoResponseData

        return {
            "data": (FacetInfoResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[FacetInfoResponseData, UnsetType] = unset, **kwargs):
        """
        Response containing facet information for an attribute, including its distinct values and occurrence counts.

        :param data: The data object containing the resource type and attributes for the facet info response.
        :type data: FacetInfoResponseData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
