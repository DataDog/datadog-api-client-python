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
    from datadog_api_client_cloud_security.v2.model.ownership_inference_list_data import OwnershipInferenceListData


class OwnershipInferenceListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_security.v2.model.ownership_inference_list_data import OwnershipInferenceListData

        return {
            "data": (OwnershipInferenceListData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: OwnershipInferenceListData, **kwargs):
        """
        The response returned when listing all current ownership inferences for a resource.

        :param data: The data wrapper for the ownership inferences collection response.
        :type data: OwnershipInferenceListData
        """
        super().__init__(kwargs)

        self_.data = data
