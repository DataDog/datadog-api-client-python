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
    from datadog_api_client_software_catalog.v2.model.campaign_response_data import CampaignResponseData


class CampaignResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_software_catalog.v2.model.campaign_response_data import CampaignResponseData

        return {
            "data": (CampaignResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CampaignResponseData, **kwargs):
        """
        Response containing campaign data.

        :param data: Campaign data.
        :type data: CampaignResponseData
        """
        super().__init__(kwargs)

        self_.data = data
